# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class AppMaster(models.Model):
    app_id = models.UUIDField(primary_key=True)
    app_uid = models.UUIDField()
    app_name = models.TextField()
    app_desc = models.TextField(blank=True, null=True)
    created_date = models.DateTimeField(blank=True, null=True)
    last_modified_date = models.DateTimeField(blank=True, null=True)
    created_by = models.TextField(blank=True, null=True)
    last_modified_by = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'app_master'


class AppRoles(models.Model):
    approleid = models.UUIDField(primary_key=True)
    appid = models.UUIDField()
    created_date = models.DateTimeField(blank=True, null=True)
    last_modified_date = models.DateTimeField(blank=True, null=True)
    created_by = models.TextField(blank=True, null=True)
    last_modified_by = models.TextField(blank=True, null=True)
    approlename = models.TextField()
    approledesc = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'app_roles'


class DataAuth(models.Model):
    menuauthid = models.UUIDField(blank=True, null=True)
    id = models.IntegerField(primary_key=True)
    approleid = models.UUIDField()
    dataauthid = models.UUIDField(blank=True, null=True)
    appid = models.UUIDField()
    dataauthjson = models.JSONField(blank=True, null=True)
    created_date = models.DateTimeField(blank=True, null=True)
    last_modified_date = models.DateTimeField(blank=True, null=True)
    userid_or_groupid = models.TextField(blank=True, null=True)
    created_by = models.TextField()
    last_modified_by = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'data_auth'


class MenuAuth(models.Model):
    menuauthid = models.UUIDField(primary_key=True)
    appid = models.UUIDField()
    roleid = models.UUIDField()
    menuauthjson = models.JSONField(blank=True, null=True)
    created_date = models.DateTimeField(blank=True, null=True)
    last_modified_date = models.DateTimeField(blank=True, null=True)
    created_by = models.TextField(blank=True, null=True)
    last_modified_by = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'menu_auth'


class MenuMaster(models.Model):
    menuid = models.UUIDField(primary_key=True)
    appid = models.UUIDField()
    menuname = models.TextField()
    created_date = models.DateTimeField(blank=True, null=True)
    last_modified_date = models.DateTimeField(blank=True, null=True)
    created_by = models.TextField(blank=True, null=True)
    last_modified_by = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'menu_master'


class RoleMapping(models.Model):
    rolemappingid = models.UUIDField(primary_key=True)
    approleid = models.UUIDField()
    created_date = models.DateTimeField(blank=True, null=True)
    last_modified_date = models.DateTimeField(blank=True, null=True)
    appid = models.UUIDField()
    userid_or_groupid = models.TextField()
    created_by = models.TextField(blank=True, null=True)
    last_modified_by = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'role_mapping'


class Tab(models.Model):
    tabid = models.UUIDField(primary_key=True)
    appid = models.UUIDField()
    menuid = models.UUIDField()
    tabname = models.TextField()
    tabdesc = models.TextField(blank=True, null=True)
    created_date = models.DateTimeField(blank=True, null=True)
    last_modified_date = models.DateTimeField(blank=True, null=True)
    created_by = models.TextField(blank=True, null=True)
    last_modified_by = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'tab'


class UserData(models.Model):
    user_id = models.IntegerField(primary_key=True)
    user_name = models.CharField(max_length=30, blank=True, null=True)
    user_password = models.CharField(max_length=40, blank=True, null=True)
    user_creation_date = models.DateTimeField(blank=True, null=True)
    created_by = models.CharField(max_length=30, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'user_data'
