class InvalidTicketException(Exception):
    pass
class InvalidTravelDateException(InvalidTicketException):
    pass
class OccupiedSeatException(InvalidTicketException):
    pass
class TicketNotFoundException(InvalidTicketException):
    pass
class VehicleAlreadyExistsException(InvalidTicketException):
    pass
class CustomerAlreadyExistsException(InvalidTicketException):
    pass
class CustomerDoesNotExistException(InvalidTicketException):
    pass
class VehicleUnavailableException(InvalidTicketException):
    pass