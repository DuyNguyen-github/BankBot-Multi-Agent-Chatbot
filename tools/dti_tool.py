"""Debt-to-income calculation tool."""
from typing import Dict, Any
import logging
from langchain.tools import Tool

logger = logging.getLogger(__name__)


def make_dti_tool() -> Tool:
    def _fn(monthly_debt: float = 0.0, monthly_income: float = 1.0) -> Dict[str, Any]:
        """Calculate DTI = monthly_debt / monthly_income"""
        logger.info("DTI tool called debt=%s income=%s", monthly_debt, monthly_income)
        try:
            dti = float(monthly_debt) / float(monthly_income)
        except Exception:
            dti = None
        return {"context": dti, "source": "calculate_dti"}

    return Tool.from_function(func=_fn, name="calculate_dti", description="Calculate the DTI for customer")
def calculate_dti(income,debt): return debt/income if income else 0
