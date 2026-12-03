# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class Agency(models.Model):
    agency_id = models.CharField(max_length=-1, blank=True, null=True)
    agency_name = models.CharField(max_length=-1, blank=True, null=True)
    agency_url = models.CharField(max_length=-1, blank=True, null=True)
    agency_timezone = models.CharField(max_length=-1, blank=True, null=True)
    agency_lang = models.CharField(max_length=-1, blank=True, null=True)
    agency_phone = models.CharField(max_length=-1, blank=True, null=True)
    agency_branding_url = models.CharField(max_length=-1, blank=True, null=True)
    agency_fare_url = models.CharField(max_length=-1, blank=True, null=True)
    agency_email = models.CharField(max_length=-1, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'agency'


class Calendar(models.Model):
    service_id = models.CharField(max_length=-1, blank=True, null=True)
    monday = models.CharField(max_length=-1, blank=True, null=True)
    tuesday = models.CharField(max_length=-1, blank=True, null=True)
    wednesday = models.CharField(max_length=-1, blank=True, null=True)
    thursday = models.CharField(max_length=-1, blank=True, null=True)
    friday = models.CharField(max_length=-1, blank=True, null=True)
    saturday = models.CharField(max_length=-1, blank=True, null=True)
    sunday = models.CharField(max_length=-1, blank=True, null=True)
    start_date = models.CharField(max_length=-1, blank=True, null=True)
    end_date = models.CharField(max_length=-1, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'calendar'


class CalendarDates(models.Model):
    service_id = models.CharField(max_length=-1, blank=True, null=True)
    date = models.CharField(max_length=-1, blank=True, null=True)
    exception_type = models.CharField(max_length=-1, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'calendar_dates'


class Frequencies(models.Model):
    trip_id = models.CharField(max_length=-1, blank=True, null=True)
    start_time = models.CharField(max_length=-1, blank=True, null=True)
    end_time = models.CharField(max_length=-1, blank=True, null=True)
    headway_secs = models.CharField(max_length=-1, blank=True, null=True)
    exact_times = models.CharField(max_length=-1, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'frequencies'


class Routes(models.Model):
    route_id = models.CharField(max_length=-1, blank=True, null=True)
    agency_id = models.CharField(max_length=-1, blank=True, null=True)
    route_short_name = models.CharField(max_length=-1, blank=True, null=True)
    route_long_name = models.CharField(max_length=-1, blank=True, null=True)
    route_desc = models.CharField(max_length=-1, blank=True, null=True)
    route_type = models.CharField(max_length=-1, blank=True, null=True)
    route_url = models.CharField(max_length=-1, blank=True, null=True)
    route_branding_url = models.CharField(max_length=-1, blank=True, null=True)
    route_color = models.CharField(max_length=-1, blank=True, null=True)
    route_text_color = models.CharField(max_length=-1, blank=True, null=True)
    route_sort_order = models.CharField(max_length=-1, blank=True, null=True)
    continuous_pickup = models.CharField(max_length=-1, blank=True, null=True)
    continuous_drop_off = models.CharField(max_length=-1, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'routes'


class Shapes(models.Model):
    shape_id = models.CharField(max_length=-1, blank=True, null=True)
    shape_pt_sequence = models.CharField(max_length=-1, blank=True, null=True)
    shape_pt_lat = models.CharField(max_length=-1, blank=True, null=True)
    shape_pt_lon = models.CharField(max_length=-1, blank=True, null=True)
    shape_dist_traveled = models.CharField(max_length=-1, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'shapes'


class StopTimes(models.Model):
    trip_id = models.CharField(max_length=-1, blank=True, null=True)
    stop_sequence = models.CharField(max_length=-1, blank=True, null=True)
    stop_id = models.CharField(max_length=-1, blank=True, null=True)
    arrival_time = models.CharField(max_length=-1, blank=True, null=True)
    departure_time = models.CharField(max_length=-1, blank=True, null=True)
    stop_headsign = models.CharField(max_length=-1, blank=True, null=True)
    pickup_type = models.CharField(max_length=-1, blank=True, null=True)
    drop_off_type = models.CharField(max_length=-1, blank=True, null=True)
    continuous_pickup = models.CharField(max_length=-1, blank=True, null=True)
    continuous_drop_off = models.CharField(max_length=-1, blank=True, null=True)
    shape_dist_traveled = models.CharField(max_length=-1, blank=True, null=True)
    timepoint = models.CharField(max_length=-1, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'stop_times'


class Stops(models.Model):
    stop_id = models.CharField(max_length=-1, blank=True, null=True)
    stop_code = models.CharField(max_length=-1, blank=True, null=True)
    stop_name = models.CharField(max_length=-1, blank=True, null=True)
    stop_desc = models.CharField(max_length=-1, blank=True, null=True)
    stop_lat = models.CharField(max_length=-1, blank=True, null=True)
    stop_lon = models.CharField(max_length=-1, blank=True, null=True)
    zone_id = models.CharField(max_length=-1, blank=True, null=True)
    stop_url = models.CharField(max_length=-1, blank=True, null=True)
    location_type = models.CharField(max_length=-1, blank=True, null=True)
    parent_station = models.CharField(max_length=-1, blank=True, null=True)
    stop_timezone = models.CharField(max_length=-1, blank=True, null=True)
    wheelchair_boarding = models.CharField(max_length=-1, blank=True, null=True)
    platform_code = models.CharField(max_length=-1, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'stops'


class Trips(models.Model):
    trip_id = models.CharField(max_length=-1, blank=True, null=True)
    route_id = models.CharField(max_length=-1, blank=True, null=True)
    service_id = models.CharField(max_length=-1, blank=True, null=True)
    trip_headsign = models.CharField(max_length=-1, blank=True, null=True)
    trip_short_name = models.CharField(max_length=-1, blank=True, null=True)
    direction_id = models.CharField(max_length=-1, blank=True, null=True)
    block_id = models.CharField(max_length=-1, blank=True, null=True)
    shape_id = models.CharField(max_length=-1, blank=True, null=True)
    wheelchair_accessible = models.CharField(max_length=-1, blank=True, null=True)
    bikes_allowed = models.CharField(max_length=-1, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'trips'
