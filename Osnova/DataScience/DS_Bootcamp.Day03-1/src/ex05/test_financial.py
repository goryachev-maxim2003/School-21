#!/usr/bin/env python3
import pytest
from financial import get_fields_of_table, field_info


def test_get_fields_of_table_normal_return():
    d = get_fields_of_table('MSFT')
    assert type(d) == dict


def test_get_fields_of_table_normal_return2():
    d = get_fields_of_table('ARQQ')
    assert type(d) == dict


def test_get_fields_of_table_error():
    with pytest.raises(ValueError, match='URL does not exist'):
        d = get_fields_of_table('fdgdfdfjdjfdh')


def test_field_info_normal_return():
    d = get_fields_of_table('MSFT')
    assert type(field_info(d, 'Total Revenue')) == tuple


def test_field_info_normal_return2():
    d = get_fields_of_table('MSFT')
    assert type(field_info(d, 'Basic EPS')) == tuple


def test_field_info_normal_error():
    d = get_fields_of_table('MSFT')
    with pytest.raises(ValueError, match='the requested field does not exist'):
        type(field_info(d, 'askflfaslfk'))

# pytest test_financial.py
