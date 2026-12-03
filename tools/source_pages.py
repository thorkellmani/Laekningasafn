#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Literal page labels, distinct from Arabic numbers and unique PDF locators."""
import re


def printed_label(heading):
    """Read a label token; preserve inferred [I], omit trailing [sic] notes."""
    match = re.search(r'(?:printed|Printed) page (\[[^\]\n]+\]|[^\s]+)', heading)
    return match[1] if match else None


def arabic_number(label):
    """Keep legacy [1] as numeric 1; never convert a Roman label."""
    match = re.fullmatch(r'(?:([0-9]+)|\[([0-9]+)\])', label or '')
    return int(match[1] or match[2]) if match else None


def matches_printed_locator(row, heading):
    label = printed_label(heading)
    if row.get('printed_page_label') != (label or ''):
        return False
    number = row['printed_page']
    expected = arabic_number(label)
    if expected is None:
        return number == ''
    return bool(re.fullmatch(r'[0-9]+', number)) and int(number) == expected
