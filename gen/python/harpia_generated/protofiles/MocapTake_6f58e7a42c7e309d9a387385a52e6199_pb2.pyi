from harpia_generated.protofiles import MocapTakeHeader_6f58e7a42c7e309d9a387385a52e6199_pb2 as _MocapTakeHeader_6f58e7a42c7e309d9a387385a52e6199_pb2
from harpia_generated.protofiles import MocapFrame_6f58e7a42c7e309d9a387385a52e6199_pb2 as _MocapFrame_6f58e7a42c7e309d9a387385a52e6199_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class MocapTake(_message.Message):
    __slots__ = ["HARPIA_ERROR", "HARPIA_ID", "HARPIA_ORIGINATOR", "HARPIA_STATUS", "frames", "header"]
    FRAMES_FIELD_NUMBER: _ClassVar[int]
    HARPIA_ERROR: str
    HARPIA_ERROR_FIELD_NUMBER: _ClassVar[int]
    HARPIA_ID: int
    HARPIA_ID_FIELD_NUMBER: _ClassVar[int]
    HARPIA_ORIGINATOR: str
    HARPIA_ORIGINATOR_FIELD_NUMBER: _ClassVar[int]
    HARPIA_STATUS: str
    HARPIA_STATUS_FIELD_NUMBER: _ClassVar[int]
    HEADER_FIELD_NUMBER: _ClassVar[int]
    frames: _containers.RepeatedCompositeFieldContainer[_MocapFrame_6f58e7a42c7e309d9a387385a52e6199_pb2.MocapFrame]
    header: _MocapTakeHeader_6f58e7a42c7e309d9a387385a52e6199_pb2.MocapTakeHeader
    def __init__(self, HARPIA_ID: _Optional[int] = ..., header: _Optional[_Union[_MocapTakeHeader_6f58e7a42c7e309d9a387385a52e6199_pb2.MocapTakeHeader, _Mapping]] = ..., frames: _Optional[_Iterable[_Union[_MocapFrame_6f58e7a42c7e309d9a387385a52e6199_pb2.MocapFrame, _Mapping]]] = ..., HARPIA_STATUS: _Optional[str] = ..., HARPIA_ERROR: _Optional[str] = ..., HARPIA_ORIGINATOR: _Optional[str] = ...) -> None: ...
