import json
import os


class DevelopmentContextError(Exception):
    """Erro de configuração do contexto de desenvolvimento."""


def ensure_development_environment():
    environment = os.getenv("GETBM_ENV", "").strip().lower()

    if environment != "development":
        raise DevelopmentContextError(
            "Contexto de desenvolvimento indisponível."
        )

    return True

def load_development_identity():
    ensure_development_environment()

    user_id = os.getenv("GETBM_DEV_USER_ID", "").strip()
    user_name = os.getenv("GETBM_DEV_USER_NAME", "").strip()

    if not user_id or not user_name:
        raise DevelopmentContextError(
            "Identidade de desenvolvimento não configurada."
        )

    return {
        "id": user_id,
        "name": user_name,
    }

def load_development_projects():
    ensure_development_environment()

    raw_projects = os.getenv("GETBM_DEV_PROJECTS", "").strip()

    if not raw_projects:
        raise DevelopmentContextError(
            "Projetos de desenvolvimento não configurados."
        )

    try:
        projects = json.loads(raw_projects)
    except json.JSONDecodeError:
        raise DevelopmentContextError(
            "Configuração de Projetos inválida."
        ) from None

    if not isinstance(projects, list) or not projects:
        raise DevelopmentContextError(
            "Lista de Projetos inválida."
        )

    validated_projects = []
    project_ids = set()

    for project in projects:
        if not isinstance(project, dict):
            raise DevelopmentContextError(
                "Configuração de Projeto inválida."
            )

        project_id = project.get("id")
        role = project.get("role")

        if (
            not isinstance(project_id, str)
            or not project_id.strip()
            or role not in ("PO", "BA")
        ):
            raise DevelopmentContextError(
                "Identificador ou papel do Projeto inválido."
            )

        project_id = project_id.strip()

        if project_id in project_ids:
            raise DevelopmentContextError(
                "Projeto duplicado na configuração."
            )

        project_ids.add(project_id)

        validated_projects.append({
            "id": project_id,
            "role": role,
        })

    return validated_projects

def load_development_context():
    identity = load_development_identity()
    projects = load_development_projects()

    default_project_id = os.getenv(
        "GETBM_DEV_DEFAULT_PROJECT_ID", ""
    ).strip()

    if not default_project_id:
        raise DevelopmentContextError(
            "Projeto padrão de desenvolvimento não configurado."
        )

    if default_project_id not in {p["id"] for p in projects}:
        raise DevelopmentContextError(
            "Projeto padrão não pertence aos Projetos permitidos."
        )

    return {
        "user": identity,
        "projects": projects,
        "default_project_id": default_project_id,
    }

def ensure_project_access(project_id):
    context = load_development_context()

    for project in context["projects"]:
        if project["id"] == project_id:
            return project

    raise DevelopmentContextError(
        "Acesso ao Projeto não permitido."
    )

def load_development_default_project():
    context = load_development_context()

    return context["default_project_id"]
