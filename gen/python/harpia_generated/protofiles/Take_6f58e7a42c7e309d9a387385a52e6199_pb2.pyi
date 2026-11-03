from harpia_generated.protofiles import TakeType_6f58e7a42c7e309d9a387385a52e6199_pb2 as _TakeType_6f58e7a42c7e309d9a387385a52e6199_pb2
from harpia_generated.protofiles import SyncEvent_6f58e7a42c7e309d9a387385a52e6199_pb2 as _SyncEvent_6f58e7a42c7e309d9a387385a52e6199_pb2
from harpia_generated.protofiles import Casting_6f58e7a42c7e309d9a387385a52e6199_pb2 as _Casting_6f58e7a42c7e309d9a387385a52e6199_pb2
from harpia_generated.protofiles import CalibrationBoard_6f58e7a42c7e309d9a387385a52e6199_pb2 as _CalibrationBoard_6f58e7a42c7e309d9a387385a52e6199_pb2
from harpia_generated.protofiles import TakeCamera_6f58e7a42c7e309d9a387385a52e6199_pb2 as _TakeCamera_6f58e7a42c7e309d9a387385a52e6199_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Take(_message.Message):
    __slots__ = ["HARPIA_ERROR", "HARPIA_ID", "HARPIA_ORIGINATOR", "HARPIA_STATUS", "board", "cameras", "casting", "end", "id", "session_id", "start", "type"]
    BOARD_FIELD_NUMBER: _ClassVar[int]
    CAMERAS_FIELD_NUMBER: _ClassVar[int]
    CASTING_FIELD_NUMBER: _ClassVar[int]
    END_FIELD_NUMBER: _ClassVar[int]
    HARPIA_ERROR: str
    HARPIA_ERROR_FIELD_NUMBER: _ClassVar[int]
    HARPIA_ID: int
    HARPIA_ID_FIELD_NUMBER: _ClassVar[int]
    HARPIA_ORIGINATOR: str
    HARPIA_ORIGINATOR_FIELD_NUMBER: _ClassVar[int]
    HARPIA_STATUS: str
    HARPIA_STATUS_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    START_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    board: _CalibrationBoard_6f58e7a42c7e309d9a387385a52e6199_pb2.CalibrationBoard
    cameras: _containers.RepeatedCompositeFieldContainer[_TakeCamera_6f58e7a42c7e309d9a387385a52e6199_pb2.TakeCamera]
    casting: _containers.RepeatedCompositeFieldContainer[_Casting_6f58e7a42c7e309d9a387385a52e6199_pb2.Casting]
    end: _SyncEvent_6f58e7a42c7e309d9a387385a52e6199_pb2.SyncEvent
    id: str
    session_id: str
    start: _SyncEvent_6f58e7a42c7e309d9a387385a52e6199_pb2.SyncEvent
    type: _TakeType_6f58e7a42c7e309d9a387385a52e6199_pb2.TakeType
    def __init__(self, HARPIA_ID: _Optional[int] = ..., id: _Optional[str] = ..., session_id: _Optional[str] = ..., type: _Optional[_Union[_TakeType_6f58e7a42c7e309d9a387385a52e6199_pb2.TakeType, str]] = ..., start: _Optional[_Union[_SyncEvent_6f58e7a42c7e309d9a387385a52e6199_pb2.SyncEvent, _Mapping]] = ..., end: _Optional[_Union[_SyncEvent_6f58e7a42c7e309d9a387385a52e6199_pb2.SyncEvent, _Mapping]] = ..., casting: _Optional[_Iterable[_Union[_Casting_6f58e7a42c7e309d9a387385a52e6199_pb2.Casting, _Mapping]]] = ..., board: _Optional[_Union[_CalibrationBoard_6f58e7a42c7e309d9a387385a52e6199_pb2.CalibrationBoard, _Mapping]] = ..., cameras: _Optional[_Iterable[_Union[_TakeCamera_6f58e7a42c7e309d9a387385a52e6199_pb2.TakeCamera, _Mapping]]] = ..., HARPIA_STATUS: _Optional[str] = ..., HARPIA_ERROR: _Optional[str] = ..., HARPIA_ORIGINATOR: _Optional[str] = ...) -> None: ...
