from pydantic import BaseModel, Field


class LoadInput(BaseModel):
    name: str
    load_type: str = Field(description="lighting, receptacle, motor, hvac, other")
    quantity: int = Field(ge=1, default=1)
    wattage: float = Field(ge=0)
    voltage: float = Field(ge=0)
    phase: int = Field(ge=1, le=3)
    distance_m: float = Field(ge=0, description="Distance from panel in meters")
    continuous: bool = Field(default=True, description="Load runs 3+ hours")


class EstimateInput(BaseModel):
    project_name: str
    code_standard: str = Field(default="PEC", pattern="^(PEC|NEC)$")
    currency: str = Field(default="USD", pattern="^(USD|AUD|PHP)$")
    pay_period: str = Field(default="hour", pattern="^(hour|day)$")
    labor_rate: float = Field(ge=0, default=50.0)
    loads: list[LoadInput] = Field(min_length=1)


class LoadOutput(BaseModel):
    name: str
    load_type: str
    quantity: int
    wattage: float
    voltage: float
    phase: int
    total_va: float
    demand_factor_label: str
    demand_factor: float
    demand_va: float
    current_a: float
    design_current_a: float
    wire_size: str
    breaker_a: int
    num_conductors: int
    conduit_size: str
    voltage_drop_pct: float
    voltage_drop_pass: bool


class ReviewCheck(BaseModel):
    parameter: str
    value: str
    status: str  # "pass", "warning", "fail"


class LoadReview(BaseModel):
    name: str
    status: str  # "pass", "warning", "fail"
    checks: list[ReviewCheck]
    recommendation: str


class EngineerReview(BaseModel):
    compliance_score: int = 0
    warnings_count: int = 0
    fail_count: int = 0
    load_reviews: list[LoadReview] = []
    general_notes: str = ""
    verdict: str = "unavailable"
    verdict_label: str = "Review unavailable"


class EstimateOutput(BaseModel):
    project_name: str
    code_standard: str
    loads: list[LoadOutput]
    total_connected_va: float
    total_demand_va: float
    wire_cost: float
    breaker_cost: float
    conduit_cost: float
    material_cost: float
    labor_hours: float
    labor_cost: float
    grand_total: float
    engineer_review: EngineerReview
