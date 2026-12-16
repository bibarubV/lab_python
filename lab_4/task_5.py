#!/usr/bin/env python3

from collections import defaultdict

def group_by_length(str_list):
    out = defaultdict(list)
    for s in str_list:
        out[len(s)].append(s)
    return dict(out)
