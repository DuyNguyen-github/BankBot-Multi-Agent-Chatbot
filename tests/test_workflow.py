from agents.main_agent import MainAgent
from agents.loan_agent import LoanAgent


def test_workflow_builds():
    main = MainAgent(None)
    loan = LoanAgent(None)
    # simple handle call
    resp = main.handle("What are bank hours?", loan_agent=loan)
    assert isinstance(resp, str)
