from tools.dti_tool import make_dti_tool


def test_dti_tool():
    tool = make_dti_tool()
    res = tool.func(monthly_debt=500.0, monthly_income=2500.0)
    assert res["context"] == 0.2
