from harpia_generated.protofiles import BodyParameter_6f58e7a42c7e309d9a387385a52e6199_pb2 as _BodyParameter_6f58e7a42c7e309d9a387385a52e6199_pb2
from harpia_generated.protofiles import BodyAsset_6f58e7a42c7e309d9a387385a52e6199_pb2 as _BodyAsset_6f58e7a42c7e309d9a387385a52e6199_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class CharacterBody(_message.Message):
    __slots__ = ["HARPIA_ERROR", "HARPIA_ID", "HARPIA_ORIGINATOR", "HARPIA_STATUS", "ancestry", "assets", "id", "name", "parameters", "sex", "targets"]
    ANCESTRY_FIELD_NUMBER: _ClassVar[int]
    ASSETS_FIELD_NUMBER: _ClassVar[int]
    HARPIA_ERROR: str
    HARPIA_ERROR_FIELD_NUMBER: _ClassVar[int]
    HARPIA_ID: int
    HARPIA_ID_FIELD_NUMBER: _ClassVar[int]
    HARPIA_ORIGINATOR: str
    HARPIA_ORIGINATOR_FIELD_NUMBER: _ClassVar[int]
    HARPIA_STATUS: str
    HARPIA_STATUS_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    PARAMETERS_FIELD_NUMBER: _ClassVar[int]
    SEX_FIELD_NUMBER: _ClassVar[int]
    TARGETS_FIELD_NUMBER: _ClassVar[int]
    ancestry: _containers.RepeatedCompositeFieldContainer[_BodyParameter_6f58e7a42c7e309d9a387385a52e6199_pb2.BodyParameter]
    assets: _containers.RepeatedCompositeFieldContainer[_BodyAsset_6f58e7a42c7e309d9a387385a52e6199_pb2.BodyAsset]
    id: str
    name: str
    parameters: _containers.RepeatedCompositeFieldContainer[_BodyParameter_6f58e7a42c7e309d9a387385a52e6199_pb2.BodyParameter]
    sex: str
    targets: _containers.RepeatedCompositeFieldContainer[_BodyParameter_6f58e7a42c7e309d9a387385a52e6199_pb2.BodyParameter]
    def __init__(self, HARPIA_ID: _Optional[int] = ..., id: _Optional[str] = ..., name: _Optional[str] = ..., sex: _Optional[str] = ..., parameters: _Optional[_Iterable[_Union[_BodyParameter_6f58e7a42c7e309d9a387385a52e6199_pb2.BodyParameter, _Mapping]]] = ..., ancestry: _Optional[_Iterable[_Union[_BodyParameter_6f58e7a42c7e309d9a387385a52e6199_pb2.BodyParameter, _Mapping]]] = ..., targets: _Optional[_Iterable[_Union[_BodyParameter_6f58e7a42c7e309d9a387385a52e6199_pb2.BodyParameter, _Mapping]]] = ..., assets: _Optional[_Iterable[_Union[_BodyAsset_6f58e7a42c7e309d9a387385a52e6199_pb2.BodyAsset, _Mapping]]] = ..., HARPIA_STATUS: _Optional[str] = ..., HARPIA_ERROR: _Optional[str] = ..., HARPIA_ORIGINATOR: _Optional[str] = ...) -> None: ...
