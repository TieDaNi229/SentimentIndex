import numpy as np
import pandas as pd
from pandas import Series, DataFrame
from cryptography.fernet import Fernet
import json
import base64
import datetime
from datetime import timedelta
from dateutil.relativedelta import relativedelta
import psycopg2
import exchange_calendars as xcales
XSHG = xcales.get_calendar('XSHG')
from hyperopt import fmin, tpe, hp, Trials
import warnings
warnings.filterwarnings('ignore')

def date_config(file):
    
    with open(file, 'r', encoding='utf-8') as file:
        content = file.read()

    return content


def encrypt_data(data, key):

    '''
    加密数据库连接串

    Parameters:
        data: 明文数据
        key: 自动生成的秘钥

    Return:
        encrypted_decode: 加密后的数据
    '''

    fernet = Fernet(key)
    encrypted_data = fernet.encrypt(data.encode())
    encrypted_decode = base64.b64encode(encrypted_data).decode()

    return encrypted_decode

