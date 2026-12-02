# Node classes the visitor returns, from `polars-python/.../visitor/expr_nodes.rs`.

import typing
from typing import Any

from polars._plr import PyExprIR as PyExprIR
from polars.datatypes import DataType

class Alias:
    @property
    def expr(self) -> int: ...
    @property
    def name(self) -> str: ...

class Column:
    @property
    def name(self) -> str: ...

class Literal:
    @property
    def value(self) -> Any: ...
    @property
    def dtype(self) -> DataType: ...

class Operator:
    Eq: Operator
    EqValidity: Operator
    NotEq: Operator
    NotEqValidity: Operator
    Lt: Operator
    LtEq: Operator
    Gt: Operator
    GtEq: Operator
    Plus: Operator
    Minus: Operator
    Multiply: Operator
    Divide: Operator
    TrueDivide: Operator
    FloorDivide: Operator
    TruncDivide: Operator
    Modulus: Operator
    And: Operator
    Or: Operator
    Xor: Operator
    LogicalAnd: Operator
    LogicalOr: Operator
    def __hash__(self) -> int: ...
    def __eq__(self, other: object) -> bool: ...

class StringFunction:
    ConcatHorizontal: StringFunction
    ConcatVertical: StringFunction
    Contains: StringFunction
    CountMatches: StringFunction
    EndsWith: StringFunction
    Extract: StringFunction
    ExtractAll: StringFunction
    ExtractGroups: StringFunction
    Find: StringFunction
    ToInteger: StringFunction
    LenBytes: StringFunction
    LenChars: StringFunction
    Lowercase: StringFunction
    JsonDecode: StringFunction
    JsonPathMatch: StringFunction
    Replace: StringFunction
    Reverse: StringFunction
    PadStart: StringFunction
    PadEnd: StringFunction
    Slice: StringFunction
    Head: StringFunction
    Tail: StringFunction
    HexEncode: StringFunction
    HexDecode: StringFunction
    Base64Encode: StringFunction
    Base64Decode: StringFunction
    StartsWith: StringFunction
    StripChars: StringFunction
    StripCharsStart: StringFunction
    StripCharsEnd: StringFunction
    StripPrefix: StringFunction
    StripSuffix: StringFunction
    SplitExact: StringFunction
    SplitN: StringFunction
    Strptime: StringFunction
    Split: StringFunction
    SplitRegex: StringFunction
    ToDecimal: StringFunction
    Titlecase: StringFunction
    Uppercase: StringFunction
    ZFill: StringFunction
    ContainsAny: StringFunction
    ReplaceMany: StringFunction
    EscapeRegex: StringFunction
    Normalize: StringFunction
    Format: StringFunction
    ExtractMany: StringFunction
    FindMany: StringFunction
    FromCodePoint: StringFunction
    FormatWithSpecs: StringFunction
    def __hash__(self) -> int: ...
    def __eq__(self, other: object) -> bool: ...

class BooleanFunction:
    Any: BooleanFunction
    All: BooleanFunction
    IsEmpty: BooleanFunction
    HasNulls: BooleanFunction
    IsNull: BooleanFunction
    IsNotNull: BooleanFunction
    IsFinite: BooleanFunction
    IsInfinite: BooleanFunction
    IsNan: BooleanFunction
    IsNotNan: BooleanFunction
    IsFirstDistinct: BooleanFunction
    IsLastDistinct: BooleanFunction
    IsUnique: BooleanFunction
    IsDuplicated: BooleanFunction
    IsBetween: BooleanFunction
    IsIn: BooleanFunction
    IsClose: BooleanFunction
    IsSorted: BooleanFunction
    AllHorizontal: BooleanFunction
    AnyHorizontal: BooleanFunction
    Not: BooleanFunction
    def __hash__(self) -> int: ...
    def __eq__(self, other: object) -> bool: ...

class TemporalFunction:
    Millennium: TemporalFunction
    Century: TemporalFunction
    Year: TemporalFunction
    IsLeapYear: TemporalFunction
    IsoYear: TemporalFunction
    Quarter: TemporalFunction
    Month: TemporalFunction
    DaysInMonth: TemporalFunction
    Week: TemporalFunction
    WeekDay: TemporalFunction
    Day: TemporalFunction
    OrdinalDay: TemporalFunction
    Time: TemporalFunction
    Date: TemporalFunction
    Datetime: TemporalFunction
    Duration: TemporalFunction
    Hour: TemporalFunction
    Minute: TemporalFunction
    Second: TemporalFunction
    Millisecond: TemporalFunction
    Microsecond: TemporalFunction
    Nanosecond: TemporalFunction
    TotalDays: TemporalFunction
    TotalHours: TemporalFunction
    TotalMinutes: TemporalFunction
    TotalSeconds: TemporalFunction
    TotalMilliseconds: TemporalFunction
    TotalMicroseconds: TemporalFunction
    TotalNanoseconds: TemporalFunction
    ToString: TemporalFunction
    CastTimeUnit: TemporalFunction
    WithTimeUnit: TemporalFunction
    ConvertTimeZone: TemporalFunction
    TimeStamp: TemporalFunction
    Truncate: TemporalFunction
    OffsetBy: TemporalFunction
    MonthStart: TemporalFunction
    MonthEnd: TemporalFunction
    BaseUtcOffset: TemporalFunction
    DSTOffset: TemporalFunction
    Round: TemporalFunction
    Replace: TemporalFunction
    ReplaceTimeZone: TemporalFunction
    Combine: TemporalFunction
    DatetimeFunction: TemporalFunction
    DateDiff: TemporalFunction
    def __hash__(self) -> int: ...
    def __eq__(self, other: object) -> bool: ...

class StructFunction:
    FieldByName: StructFunction
    RenameFields: StructFunction
    DropFields: StructFunction
    PrefixFields: StructFunction
    SuffixFields: StructFunction
    JsonEncode: StructFunction
    WithFields: StructFunction
    MapFieldNames: StructFunction
    def __hash__(self) -> int: ...
    def __eq__(self, other: object) -> bool: ...

class ListFunction:
    Concat: ListFunction
    Contains: ListFunction
    DropNulls: ListFunction
    Get: ListFunction
    Length: ListFunction
    Sort: ListFunction
    SetOperation: ListFunction
    Sample: ListFunction
    Slice: ListFunction
    Shift: ListFunction
    Gather: ListFunction
    GatherEvery: ListFunction
    CountMatches: ListFunction
    Sum: ListFunction
    Max: ListFunction
    Min: ListFunction
    Mean: ListFunction
    Median: ListFunction
    Std: ListFunction
    Var: ListFunction
    ArgMin: ListFunction
    ArgMax: ListFunction
    Diff: ListFunction
    Join: ListFunction
    ToArray: ListFunction
    ToStruct: ListFunction
    def __hash__(self) -> int: ...
    def __eq__(self, other: object) -> bool: ...

class ArrayFunction:
    Length: ArrayFunction
    Min: ArrayFunction
    Max: ArrayFunction
    Sum: ArrayFunction
    Dot: ArrayFunction
    ToList: ArrayFunction
    Std: ArrayFunction
    Var: ArrayFunction
    Mean: ArrayFunction
    Median: ArrayFunction
    Sort: ArrayFunction
    ArgMin: ArrayFunction
    ArgMax: ArrayFunction
    Get: ArrayFunction
    Join: ArrayFunction
    Contains: ArrayFunction
    CountMatches: ArrayFunction
    Shift: ArrayFunction
    Explode: ArrayFunction
    Concat: ArrayFunction
    Slice: ArrayFunction
    ToStruct: ArrayFunction
    def __hash__(self) -> int: ...
    def __eq__(self, other: object) -> bool: ...

class RollingFunction:
    Min: RollingFunction
    Max: RollingFunction
    Mean: RollingFunction
    Sum: RollingFunction
    Quantile: RollingFunction
    Var: RollingFunction
    Std: RollingFunction
    Rank: RollingFunction
    Skew: RollingFunction
    Kurtosis: RollingFunction
    CorrCov: RollingFunction
    def __hash__(self) -> int: ...
    def __eq__(self, other: object) -> bool: ...

class EwmFunction:
    Mean: EwmFunction
    Sum: EwmFunction
    Std: EwmFunction
    Var: EwmFunction
    MeanBy: EwmFunction
    SumBy: EwmFunction
    def __hash__(self) -> int: ...
    def __eq__(self, other: object) -> bool: ...

class RollingFunctionBy:
    MinBy: RollingFunctionBy
    MaxBy: RollingFunctionBy
    MeanBy: RollingFunctionBy
    SumBy: RollingFunctionBy
    QuantileBy: RollingFunctionBy
    VarBy: RollingFunctionBy
    StdBy: RollingFunctionBy
    RankBy: RollingFunctionBy
    def __hash__(self) -> int: ...
    def __eq__(self, other: object) -> bool: ...

class BinaryExpr:
    @property
    def left(self) -> int: ...
    @property
    def op(self) -> Operator: ...
    @property
    def right(self) -> int: ...

class Cast:
    @property
    def expr(self) -> int: ...
    @property
    def dtype(self) -> DataType: ...
    @property
    def options(self) -> int: ...

class Sort:
    @property
    def expr(self) -> int: ...
    @property
    def options(self) -> tuple[bool, bool, bool]: ...

class Gather:
    @property
    def expr(self) -> int: ...
    @property
    def idx(self) -> int: ...
    @property
    def scalar(self) -> bool: ...

class Filter:
    @property
    def input(self) -> int: ...
    @property
    def by(self) -> int: ...

class SortBy:
    @property
    def expr(self) -> int: ...
    @property
    def by(self) -> list[int]: ...
    @property
    def sort_options(self) -> tuple[bool, list[bool], list[bool]]: ...

class Agg:
    @property
    def name(self) -> str: ...
    @property
    def arguments(self) -> list[int]: ...
    @property
    def options(self) -> Any: ...

class Ternary:
    @property
    def predicate(self) -> int: ...
    @property
    def truthy(self) -> int: ...
    @property
    def falsy(self) -> int: ...

class Function:
    @property
    def input(self) -> list[int]: ...
    @property
    def function_data(self) -> Any: ...
    @property
    def options(self) -> Any: ...

class Slice:
    @property
    def input(self) -> int: ...
    @property
    def offset(self) -> int: ...
    @property
    def length(self) -> int: ...

class Len:
    @property
    def expr(self) -> int: ...
    @property
    def evaluation(self) -> list[PyExprIR]: ...
    @property
    def variant(self) -> str: ...

class Explode:
    @property
    def expr(self) -> int: ...
    @property
    def options(self) -> tuple[bool, bool]: ...

class Window:
    @property
    def function(self) -> int: ...
    @property
    def partition_by(self) -> list[int]: ...
    @property
    def order_by(self) -> int | None: ...
    @property
    def order_by_descending(self) -> bool: ...
    @property
    def order_by_nulls_last(self) -> bool: ...
    @property
    def options(self) -> WindowMapping: ...

class Rolling:
    @property
    def function(self) -> int: ...
    @property
    def index_column(self) -> int: ...
    @property
    def period(self) -> tuple[int, int, int, int, bool, bool]: ...
    @property
    def offset(self) -> tuple[int, int, int, int, bool, bool]: ...
    @property
    def closed_window(self) -> typing.Literal["left", "right", "both", "none"]: ...

class WindowMapping:
    @property
    def kind(self) -> str: ...

class RollingGroupOptions:
    @property
    def index_column(self) -> str: ...
    @property
    def period(self) -> tuple[int, int, int, int, bool, bool]: ...
    @property
    def offset(self) -> tuple[int, int, int, int, bool, bool]: ...
    @property
    def closed_window(self) -> typing.Literal["left", "right", "both", "none"]: ...

class DynamicGroupOptions:
    @property
    def index_column(self) -> str: ...
    @property
    def every(self) -> tuple[int, int, int, int, bool, bool]: ...
    @property
    def period(self) -> tuple[int, int, int, int, bool, bool]: ...
    @property
    def offset(self) -> tuple[int, int, int, int, bool, bool]: ...
    @property
    def label(self) -> str: ...
    @property
    def include_boundaries(self) -> bool: ...
    @property
    def closed_window(self) -> typing.Literal["left", "right", "both", "none"]: ...
    @property
    def start_by(self) -> str: ...

class GroupbyOptions:
    @property
    def slice(self) -> tuple[int, int] | None: ...
    @property
    def dynamic(self) -> DynamicGroupOptions | None: ...
    @property
    def rolling(self) -> RollingGroupOptions | None: ...
