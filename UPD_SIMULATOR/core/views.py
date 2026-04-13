from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db import connection

from app_operations import METHODS

import uuid
import pandas as pd
import json
import yaml
from datetime import datetime

import logging

logger = logging.getLogger(__name__)

def test_view(request):
    logger.info("This is a test log from core app")
    
# =======================
# AUTH VIEW
# =======================
class AuthView(APIView):
    def post(self, request):
        data = request.data
        user = data.get("USER")
        password = data.get("PASSWORD")

        if not user or not password:
            logger.debug("Error : User & password Required")
            return Response({"error": "USER & PASSWORD required"}, status=400)

        query = "SELECT user_password FROM user_data WHERE user_name = %s"

        df = pd.read_sql(query, connection, params=(user,))

        if df.empty or df.iloc[0]["user_password"] != password:
            logger.debug("Error : Invalid Credentials")
            return Response({"error": "Invalid credentials"}, status=401)
        logger.debug(f"Login Successful {user} ")
        return Response({"message": "Login successful", "USER": user})


# =======================
# BASE CRUD HANDLER
# =======================
class BaseAPIView(APIView):

    db = "UPD"
    table = None

    def post(self, request):
        data = request.data
        action = data.get("ACTION")
        user = data.get("USER")
        params = data.get("PARAMS", {})

        if not action:
            logger.debug("Error : Action required in payload")
            return Response({"error": "ACTION required"}, status=400)

        if action == "CREATE":
            return self.create(user, params)

        elif action == "READ":
            return self.read()

        elif action == "UPDATE":
            return self.update(user, params)

        elif action == "DELETE":
            return self.delete(params)
        logger.debug("Invalid Action in payload")
        return Response({"error": "Invalid ACTION"}, status=400)

    def create(self, user, params):
        logger.debug("Error : Not Implemented")
        return Response({"error": "Not implemented"}, status=400)

    def read(self):
        result = METHODS["READ"](self.db, self.table, None, "*", None)
        return Response(result)

    def update(self, user, params):
        result = METHODS["UPDATE"](
            self.db,
            self.table,
            params.get("UPDATES", {}),
            params.get("CONDITIONS", {})
        )
        return Response(result)

    def delete(self, params):
        result = METHODS["DELETE"](
            self.db,
            self.table,
            params.get("CONDITIONS", {})
        )
        return Response(result)


# =======================
# APP MASTER
# =======================
class AppMasterView(BaseAPIView):
    table = "app_master"

    def create(self, user, params):
        params.update({
            "app_id": str(uuid.uuid4()),
            "app_uid": str(uuid.uuid4()),
            "created_by": user,
            "last_modified_by": user
        })
        result = METHODS["CREATE"](self.db, self.table, params)
        return Response(result, status=201)


# =======================
# APP ROLES
# =======================
class AppRolesView(BaseAPIView):
    table = "app_roles"

    def create(self, user, params):
        now = datetime.now().strftime("%y-%m-%d %H:%M:%S")
        params.update({
            "approleid": str(uuid.uuid4()),
            "appid": str(uuid.uuid4()),
            "created_by": user,
            "last_modified_by": user,
            "created_date": now,
            "last_modified_date": now
        })
        result = METHODS["CREATE"](self.db, self.table, params)
        return Response(result, status=201)


# =======================
# MENU MASTER
# =======================
class MenuMasterView(BaseAPIView):
    table = "menu_master"

    def create(self, user, params):
        now = datetime.now().strftime("%y-%m-%d %H:%M:%S")
        params.update({
            "menuid": str(uuid.uuid4()),
            "created_by": user,
            "created_date": now,
            "last_modified_by": user,
            "last_modified_date": now
        })
        return Response(METHODS["CREATE"](self.db, self.table, params), status=201)


# =======================
# MENU AUTH
# =======================
class MenuAuthView(BaseAPIView):
    table = "menu_auth"

    def create(self, user, params):
        now = datetime.now().strftime("%y-%m-%d %H:%M:%S")

        if "menuauthjson" in params and isinstance(params["menuauthjson"], dict):
            params["menuauthjson"] = json.dumps(params["menuauthjson"])

        params.update({
            "created_by": user,
            "last_modified_by": user,
            "created_date": now,
            "last_modified_date": now
        })

        return Response(METHODS["CREATE"](self.db, self.table, params), status=201)


# =======================
# DATA AUTH
# =======================
class DataAuthView(BaseAPIView):
    table = "data_auth"

    def create(self, user, params):
        now = datetime.now().strftime("%y-%m-%d %H:%M:%S")

        params.update({
            "dataauthid": str(uuid.uuid4()),
            "created_by": user,
            "last_modified_by": user,
            "created_date": now,
            "last_modified_date": now
        })

        if "dataauthjson" in params:
            params["dataauthjson"] = json.dumps(params["dataauthjson"])

        return Response(METHODS["CREATE"](self.db, self.table, params), status=201)


# =======================
# USER MASTER
# =======================
class UserMasterView(BaseAPIView):
    table = "user_data"

    def create(self, user, params):
        params.update({
            "user_id": str(uuid.uuid4()),
            "created_by": user,
            "user_creation_date": datetime.now().strftime("%y-%m-%d")
        })
        return Response(METHODS["CREATE"](self.db, self.table, params), status=201)


# =======================
# ROLE MAPPING
# =======================
class RoleMappingView(BaseAPIView):
    table = "role_mapping"

    def create(self, user, params):
        now = datetime.now().strftime("%d-%m-%y %H:%M:%S")
        params.update({
            "rolemappingid": str(uuid.uuid4()),
            "created_by": user,
            "last_modified_by": user,
            "created_date": now,
            "last_modified_date": now
        })
        return Response(METHODS["CREATE"](self.db, self.table, params), status=201)


# =======================
# QUERY BASED APIs
# =======================
def load_queries():
    with open("common/queries.yaml", "r") as file:
        return yaml.safe_load(file)


class DataAuthIDView(APIView):
    def post(self, request):
        appname = request.data.get("APP_NAME")

        if not appname:
            return Response({"error": "APP_NAME required"}, status=400)

        queries = load_queries()
        query = queries["Data_auth_id"].format(appname)

        df = pd.read_sql(query, connection)

        if df.empty:
            return Response({"error": "No data found"}, status=400)

        return Response({"DATA": df.to_dict(orient="records")})


class MenuAuthIDView(APIView):
    def post(self, request):
        appname = request.data.get("APP_NAME")

        if not appname:
            return Response({"error": "APP_NAME required"}, status=400)

        queries = load_queries()
        query = queries["Menu_auth_id"].format(appname)

        df = pd.read_sql(query, connection)

        if df.empty:
            return Response({"error": "No data found"}, status=400)

        return Response({"DATA": df.to_dict(orient="records")})
    


from django.http import JsonResponse
from .app_operations import READ, print_connection_info

# Replace 'your_table' with actual table name
TABLE_NAME = "app_master"


def api1(request):
    print_connection_info("API 1")
    data = READ(None, TABLE_NAME)
    return JsonResponse(data)


def api2(request):
    print_connection_info("API 2")
    data = READ(None, TABLE_NAME)
    return JsonResponse(data)


def api3(request):
    print_connection_info("API 3")
    data = READ(None, TABLE_NAME)
    return JsonResponse(data)