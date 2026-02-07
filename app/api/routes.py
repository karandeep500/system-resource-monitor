from fastapi import APIRouter
from typing import List
from app.services.system_service import get_system_stats
from app.services.process_service import get_top_processes, kill_process
from app.models.schemas import SystemStats, ProcessInfo, MessageResponse

router = APIRouter()

@router.get("/system", response_model=SystemStats)
def system_stats():
    return get_system_stats()


@router.get("/processes", response_model=List[ProcessInfo])
def processes(limit: int = 5):
    return get_top_processes(limit)


@router.post("/kill/{pid}", response_model=MessageResponse)
def terminate_process(pid: int):
    return kill_process(pid)