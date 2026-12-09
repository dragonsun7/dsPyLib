"""
    BJson对某些Python类型不能处理，需要转换为标准类型

    使用示例：
        日志 = BinaryJSONField(dumps=BinaryJSONDumps)  # 使用自定义的 BinaryJSONDumps 编码器
"""
import functools
import json
import math
from datetime import date, datetime
from decimal import Decimal
from enum import Enum
from typing import Any

import numpy


class BinaryJSONEncoder(json.JSONEncoder):

    def default(self, o: Any) -> Any:
        # float
        if isinstance(o, float):
            return o if math.isfinite(o) else None

        # numpy 浮点
        if isinstance(o, numpy.floating):
            value = float(o)
            return value if math.isfinite(value) else None

        # numpy 布尔
        if isinstance(o, numpy.bool_):
            return bool(o)

        # numpy 整数
        if isinstance(o, numpy.integer):
            return int(o)

        # numpy 数组
        if isinstance(o, numpy.ndarray):
            return o.tolist()

        # numpy 时间
        if isinstance(o, numpy.datetime64):
            return str(o)

        # 其它 numpy 标量
        if isinstance(o, numpy.generic):
            return o.item()

        # Decimal
        if isinstance(o, Decimal):
            return str(o) if o.is_finite() else None  # Decimal 要用它自己的 is_finite()

        # 日期时间
        if isinstance(o, (datetime, date)):
            return o.isoformat()

        # 枚举
        if isinstance(o, Enum):
            return o.name

        return super().default(o)


BinaryJSONDumps = functools.partial(
    json.dumps,
    cls=BinaryJSONEncoder,
    ensure_ascii=False
)
