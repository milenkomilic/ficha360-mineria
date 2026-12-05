"""Silver layer for SNIFA: data contract (pydantic) and quarantine of failing records."""

from typing import Any

from pydantic import BaseModel, Field, ValidationError, computed_field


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
