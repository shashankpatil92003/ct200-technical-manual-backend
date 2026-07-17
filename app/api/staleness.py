from fastapi import APIRouter

from app.versioning.staleness import StalenessChecker

router = APIRouter()


@router.post("/staleness/update")
def update():

    return StalenessChecker().update()