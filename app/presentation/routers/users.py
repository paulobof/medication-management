"""Users CRUD router."""

from fastapi import APIRouter, Form, Request
from fastapi.responses import HTMLResponse

from app.application.dtos.user_dto import CreateUserDTO, UpdateUserDTO
from app.application.use_cases.users import CreateUser, ListUsers, UpdateUser
from app.presentation.dependencies import UserRepoDep
from app.presentation.template_engine import templates

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/", response_class=HTMLResponse)
def list_users(request: Request, repo: UserRepoDep):
    use_case = ListUsers(repo)
    users = use_case.execute()
    return templates.TemplateResponse(request, "users/list.html", {"users": users})


@router.get("/new", response_class=HTMLResponse)
def new_user_form(request: Request):
    return templates.TemplateResponse(request, "users/form.html", {})


@router.post("/", response_class=HTMLResponse)
def create_user(
    request: Request,
    repo: UserRepoDep,
    name: str = Form(...),
    nickname: str = Form(...),
    phone: str = Form(...),
):
    dto = CreateUserDTO(name=name, nickname=nickname, phone=phone)
    use_case = CreateUser(repo)
    use_case.execute(dto)
    use_case_list = ListUsers(repo)
    users = use_case_list.execute()
    return templates.TemplateResponse(
        request,
        "users/list.html",
        {"users": users},
        headers={"HX-Trigger": "userChanged"},
    )


@router.get("/{user_id}/edit", response_class=HTMLResponse)
def edit_user_form(request: Request, user_id: str, repo: UserRepoDep):
    user = repo.get_by_id(user_id)
    return templates.TemplateResponse(request, "users/form.html", {"user": user})


@router.put("/{user_id}", response_class=HTMLResponse)
def update_user(
    request: Request,
    user_id: str,
    repo: UserRepoDep,
    name: str = Form(...),
    nickname: str = Form(...),
    phone: str = Form(...),
    active: bool = Form(True),
):
    dto = UpdateUserDTO(name=name, nickname=nickname, phone=phone, active=active)
    use_case = UpdateUser(repo)
    use_case.execute(user_id, dto)
    use_case_list = ListUsers(repo)
    users = use_case_list.execute()
    return templates.TemplateResponse(
        request,
        "users/list.html",
        {"users": users},
        headers={"HX-Trigger": "userChanged"},
    )


@router.delete("/{user_id}", response_class=HTMLResponse)
def delete_user(user_id: str, repo: UserRepoDep):
    dto = UpdateUserDTO(
        name="",  # Won't matter, we just deactivate
        nickname="",
        phone="0000000000",
        active=False,
    )
    user = repo.get_by_id(user_id)
    if user:
        dto = UpdateUserDTO(
            name=user.name,
            nickname=user.nickname,
            phone=user.phone,
            active=False,
        )
        use_case = UpdateUser(repo)
        use_case.execute(user_id, dto)
    return HTMLResponse(content="", headers={"HX-Trigger": "userChanged"})
