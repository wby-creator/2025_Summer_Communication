from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class StringRequest(_message.Message):
    __slots__ = ("input", "op")
    class Operation(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UPPER: _ClassVar[StringRequest.Operation]
        LOWER: _ClassVar[StringRequest.Operation]
        REVERSE: _ClassVar[StringRequest.Operation]
    UPPER: StringRequest.Operation
    LOWER: StringRequest.Operation
    REVERSE: StringRequest.Operation
    INPUT_FIELD_NUMBER: _ClassVar[int]
    OP_FIELD_NUMBER: _ClassVar[int]
    input: str
    op: StringRequest.Operation
    def __init__(self, input: _Optional[str] = ..., op: _Optional[_Union[StringRequest.Operation, str]] = ...) -> None: ...

class BatchStringRequest(_message.Message):
    __slots__ = ("requests",)
    REQUESTS_FIELD_NUMBER: _ClassVar[int]
    requests: _containers.RepeatedCompositeFieldContainer[StringRequest]
    def __init__(self, requests: _Optional[_Iterable[_Union[StringRequest, _Mapping]]] = ...) -> None: ...

class StringResponse(_message.Message):
    __slots__ = ("result",)
    RESULT_FIELD_NUMBER: _ClassVar[int]
    result: str
    def __init__(self, result: _Optional[str] = ...) -> None: ...
