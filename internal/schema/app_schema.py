from flask_wtf import FlaskForm
from wtforms import StringField
from wtforms.validators import DataRequired, Length


class CompletionReq(FlaskForm):
    '''基础聊天请求校验'''
    # 必填，长度最大2000
    query = StringField(
        "query",
        validators=[
            DataRequired("用户提问必填"),
            Length(max=2000, message="用户提问消息长度最大是2000"),
        ],
    )
