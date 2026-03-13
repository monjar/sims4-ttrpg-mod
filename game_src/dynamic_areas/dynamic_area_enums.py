# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\dynamic_areas\dynamic_area_enums.py
# Compiled at: 2025-02-19 17:27:16
# Size of source mod 2**32: 418 bytes
import enum

class DynamicAreaType(enum.Int):
    INVALID = -1
    BUSINESS_RESIDENTIAL = 0
    BUSINESS_PUBLIC = 1
    BUSINESS_EMPLOYEES_ONLY = 2
    COUNT = 3
