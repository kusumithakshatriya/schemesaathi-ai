from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import or_
from sqlalchemy.orm import Session, selectinload

from backend.app.db.database import get_db
from backend.app.models.scheme import Scheme


router = APIRouter(
    prefix="/schemes",
    tags=["Schemes"],
)


@router.get("/")
def get_all_schemes(
    db: Session = Depends(get_db),
):
    """
    Get all active government schemes.
    """

    schemes = (
        db.query(Scheme)
        .filter(Scheme.is_active.is_(True))
        .order_by(Scheme.id)
        .all()
    )

    return {
        "total_schemes": len(schemes),
        "schemes": [
            {
                "id": scheme.id,
                "name": scheme.name,
                "description": scheme.description,
                "ministry": scheme.ministry,
                "category": scheme.category,
                "state_scope": scheme.state_scope,
                "benefits": scheme.benefits,
                "required_documents": scheme.required_documents,
                "application_url": scheme.application_url,
                "official_source": scheme.official_source,
                "last_verified_at": scheme.last_verified_at,
            }
            for scheme in schemes
        ],
    }


@router.get("/search")
def search_schemes(
    q: str | None = Query(
        default=None,
        description="Search by scheme name or description",
    ),
    category: str | None = Query(
        default=None,
        description="Filter by scheme category",
    ),
    ministry: str | None = Query(
        default=None,
        description="Filter by ministry",
    ),
    state: str | None = Query(
        default=None,
        description="Filter by state or All India",
    ),
    db: Session = Depends(get_db),
):
    """
    Search and filter active government schemes.

    All filters are optional and can be combined.
    """

    query = (
        db.query(Scheme)
        .filter(Scheme.is_active.is_(True))
    )

    # Search by scheme name or description
    if q:
        search_term = f"%{q.strip()}%"

        query = query.filter(
            or_(
                Scheme.name.ilike(search_term),
                Scheme.description.ilike(search_term),
            )
        )

    # Filter by category
    if category:
        query = query.filter(
            Scheme.category.ilike(category.strip())
        )

    # Filter by ministry
    if ministry:
        query = query.filter(
            Scheme.ministry.ilike(ministry.strip())
        )

    # Filter by state
    if state:
        state_value = state.strip()

        query = query.filter(
            or_(
                Scheme.state_scope.ilike(state_value),
                Scheme.state_scope.ilike("All India"),
            )
        )

    schemes = query.order_by(Scheme.id).all()

    return {
        "total_results": len(schemes),
        "filters": {
            "q": q,
            "category": category,
            "ministry": ministry,
            "state": state,
        },
        "schemes": [
            {
                "id": scheme.id,
                "name": scheme.name,
                "description": scheme.description,
                "ministry": scheme.ministry,
                "category": scheme.category,
                "state_scope": scheme.state_scope,
                "benefits": scheme.benefits,
                "required_documents": scheme.required_documents,
                "application_url": scheme.application_url,
                "official_source": scheme.official_source,
                "last_verified_at": scheme.last_verified_at,
            }
            for scheme in schemes
        ],
    }


@router.get("/{scheme_id}/documents")
def get_scheme_documents(
    scheme_id: int,
    db: Session = Depends(get_db),
):
    """
    Get the document checklist required for a specific
    government scheme.
    """

    scheme = (
        db.query(Scheme)
        .filter(
            Scheme.id == scheme_id,
            Scheme.is_active.is_(True),
        )
        .first()
    )

    if not scheme:
        raise HTTPException(
            status_code=404,
            detail="Government scheme not found",
        )

    documents = scheme.required_documents or []

    return {
        "scheme_id": scheme.id,
        "scheme_name": scheme.name,
        "total_documents": len(documents),
        "required_documents": documents,
        "application_url": scheme.application_url,
        "official_source": scheme.official_source,
    }

@router.get("/{scheme_id}/application-guidance")
def get_application_guidance(
    scheme_id: int,
    db: Session = Depends(get_db),
):
    """
    Get application guidance for a specific government scheme.
    """

    scheme = (
        db.query(Scheme)
        .filter(
            Scheme.id == scheme_id,
            Scheme.is_active.is_(True),
        )
        .first()
    )

    if not scheme:
        raise HTTPException(
            status_code=404,
            detail="Government scheme not found",
        )

    return {
        "scheme_id": scheme.id,
        "scheme_name": scheme.name,
        "application_steps": scheme.application_steps or [],
        "required_documents": scheme.required_documents,
        "application_url": scheme.application_url,
        "official_source": scheme.official_source,
    }

    
@router.get("/{scheme_id}")
def get_scheme(
    scheme_id: int,
    db: Session = Depends(get_db),
):
    """
    Get details of a specific government scheme,
    including its eligibility rules.
    """

    scheme = (
        db.query(Scheme)
        .options(selectinload(Scheme.eligibility_rules))
        .filter(
            Scheme.id == scheme_id,
            Scheme.is_active.is_(True),
        )
        .first()
    )

    if not scheme:
        raise HTTPException(
            status_code=404,
            detail="Government scheme not found",
        )

    return {
        "id": scheme.id,
        "name": scheme.name,
        "description": scheme.description,
        "ministry": scheme.ministry,
        "category": scheme.category,
        "state_scope": scheme.state_scope,
        "benefits": scheme.benefits,
        "required_documents": scheme.required_documents,
        "application_url": scheme.application_url,
        "official_source": scheme.official_source,
        "last_verified_at": scheme.last_verified_at,
        "eligibility_rules": [
            {
                "id": rule.id,
                "field": rule.field,
                "operator": rule.operator,
                "value": rule.value,
                "description": rule.description,
            }
            for rule in scheme.eligibility_rules
        ],
    }