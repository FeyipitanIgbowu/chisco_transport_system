class InvalidTicketException(Exception):
    pass
class InvalidTravelDateException(InvalidTicketException):
    pass
class OccupiedSeatException(InvalidTicketException):
    pass
class TicketNotFoundException(InvalidTicketException):
    pass