from pydantic import BaseModel
from typing import List, Optional, Dict

class AlertSchema(BaseModel):
    cpu_alert: Optional[str] = None
    memory_alert: Optional[str] = None

class SystemStats(BaseModel):
    cpu_usage: float
    memory_usage: float
    disk_usage: float
    alerts: Dict[str, str] = {}

class ProcessInfo(BaseModel):
    pid: int
    name: str
    cpu_percent: float

class ProcessList(BaseModel):
    processes: List[ProcessInfo]

class MessageResponse(BaseModel):
    message: str