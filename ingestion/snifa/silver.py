"""Silver layer for SNIFA: data contract (pydantic) and quarantine of failing records."""

import re
from typing import Any

from pydantic import BaseModel, Field, ValidationError, ValidationInfo, computed_field, field_validator


class RcaRecord(BaseModel):
    nombre: str = Field(min_length=1)
    titular: str = ""
    rca_numero: str = Field(pattern=r"^\d+$")
    rca_anio: int = Field(ge=1990, le=2100)
    seia_expediente_id: str | None = Field(default=None, pattern=r"^\d+$")

    @computed_field  # type: ignore[prop-decorator]
    @property
    def rca_key(self) -> str:
        """Normalized 'N/YYYY' key: leading zeros of the number are dropped."""
        return f"{int(self.rca_numero)}/{self.rca_anio}"


class SancionRecord(BaseModel):
    """Procedimiento sancionatorio (SNIFA /Sancionatorio/Ficha/<id>)."""

    expediente: str = Field(pattern=r"^[A-Z]-\d+-\d{4}$")
    fecha_inicio: str = Field(pattern=r"^\d{4}-\d{2}-\d{2}$")
    fecha_termino: str | None = Field(default=None, pattern=r"^\d{4}-\d{2}-\d{2}$")
    estado: str = Field(min_length=1)
    multa_uta: int = Field(ge=0)
    estado_pago: str = ""
    rcas_infringidas: list[str] = Field(default_factory=list)

    @field_validator("multa_uta", mode="before")
    @classmethod
    def _uta_from_text(cls, value: Any) -> Any:
        """'809 U.T.A.' -> 809. Un monto sin U.T.A. se rechaza."""
        if isinstance(value, int):
            return value
        match = re.fullmatch(r"\s*(\d+)\s*U\.?T\.?A\.?\s*", str(value))
        if match is None:
            raise ValueError("multa sin formato U.T.A.")
        return int(match.group(1))

    @field_validator("fecha_termino")
    @classmethod
    def _termino_not_before_inicio(cls, value: str | None, info: ValidationInfo) -> str | None:
        inicio = info.data.get("fecha_inicio")
        if value is not None and inicio is not None and value < inicio:
            raise ValueError("fecha_termino anterior a fecha_inicio")
        return value


class FiscalizacionRecord(BaseModel):
    """Fiscalización (SNIFA /Fiscalizacion/Ficha/<id>)."""

    expediente: str = Field(min_length=1)
    kind: str = Field(min_length=1)
    year: int = Field(ge=1990, le=2100)


def _errors(error: ValidationError) -> str:
    fields = []
    for e in error.errors():
        loc = e["loc"][0] if e["loc"] else e["msg"]
        fields.append(str(loc))
    return "invalid fields: " + ", ".join(fields)


def _split(
    rows: list[dict[str, Any]], model: type[BaseModel], mapping: dict[str, str] | None = None
) -> tuple[list[Any], list[dict[str, Any]]]:
    valid: list[Any] = []
    quarantine: list[dict[str, Any]] = []
    for row in rows:
        data = {(mapping or {}).get(k, k): v for k, v in row.items()}
        try:
            valid.append(model.model_validate({k: v for k, v in data.items() if k in model.model_fields}))
        except ValidationError as error:
            quarantine.append({"row": row, "error": _errors(error)})
    return valid, quarantine


def to_silver_sanciones(rows: list[dict[str, Any]]) -> tuple[list[SancionRecord], list[dict[str, Any]]]:
    """Valida procedimientos sancionatorios. Lo que falla va a cuarentena con el motivo."""
    return _split(rows, SancionRecord, mapping={"multa": "multa_uta"})


def to_silver_fiscalizaciones(rows: list[dict[str, Any]]) -> tuple[list[FiscalizacionRecord], list[dict[str, Any]]]:
    """Valida fiscalizaciones. Lo que falla va a cuarentena con el motivo."""
    return _split(rows, FiscalizacionRecord)


def to_silver_rcas(rows: list[dict[str, Any]]) -> tuple[list[RcaRecord], list[dict[str, Any]]]:
    """Validate parsed rows. Failing rows go to quarantine with the reason, never silently dropped."""
    valid: list[RcaRecord] = []
    quarantine: list[dict[str, Any]] = []
    for row in rows:
        try:
            valid.append(RcaRecord.model_validate({k: v for k, v in row.items() if k in RcaRecord.model_fields}))
        except ValidationError as error:
            fields = ", ".join(str(e["loc"][0]) for e in error.errors())
            quarantine.append({"row": row, "error": f"invalid fields: {fields}"})
    return valid, quarantine
