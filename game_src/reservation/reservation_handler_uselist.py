# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\reservation\reservation_handler_uselist.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 637 bytes
from reservation.reservation_handler import _ReservationHandler
from reservation.reservation_result import ReservationResult

class ReservationHandlerUseList(_ReservationHandler):

    def allows_reservation(self, other_reservation_handler):
        return ReservationResult.TRUE
