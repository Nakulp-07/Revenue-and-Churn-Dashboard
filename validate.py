"""Run python validate.py to check all reference cases, without starting the web server."""
from model import model
d=model()
assert len(d)==68059
def check(frame,expected):
    users=frame.CustomerID.nunique()
    active=frame.loc[frame.BillMonth==frame.BillMonth.max(),'CustomerID'].nunique()
    leavers=frame.loc[frame.Left.eq(1),'CustomerID'].nunique()
    result=(frame.AmountINR.sum(),active,round(100*leavers/users,2),round(frame.AmountINR.mean(),2))
    assert result==expected,(result,expected)
    print('Passed',expected)
check(d,(65807202,7182,13.89,966.91))
check(d[(d.BillMonth>='2026-06')&(d.Region=='South')&(d.PlanCategory=='Premium')],(4256927,637,9.94,1220.45))
check(d[d.BillMonth=='2026-11'],(6954510,7182,1.56,968.32))
check(d[d.Region=='North'],(16116070,1756,12.90,973.02))
check(d[d.PlanCategory=='Ultra'],(9344770,501,18.68,2026.19))
