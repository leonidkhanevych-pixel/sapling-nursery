import os
from abc import ABC, abstractmethod

class SaplingException(Exception):
    pass

class NotNumberException(SaplingException):
    pass

class FileError(SaplingException):
    pass

class OverflowException(SaplingException):
    pass
