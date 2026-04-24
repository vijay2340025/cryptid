from fastapi import Depends, HTTPException
from fastapi.security import HTTPBasic, HTTPBasicCredentials

basic = HTTPBasic()


def auth_user(cred: HTTPBasicCredentials = Depends(basic)) -> None:
    if cred.username != "admin" or cred.password != "admin":
        raise HTTPException(status_code=401, detail="Incorrect username or password")
