#!/usr/bin/python3
def add_tuple(tuple_a=(), tuple_b=()):
    if len(tuple_a) >= 1:
        first_a = tuple_a[0]
    else:
        first_a = 0
    if len(tuple_a) >= 2:
        second_a = tuple_a[1]
    else:
        second_a = 0
    if len(tuple_b) >= 1:
        first_b = tuple_b[0]
    else:
        first_b = 0
    if len(tuple_b) >= 2:
        second_b = tuple_b[1]
    else:
        second_b = 0
    sum_1 = first_a + first_b
    sum_2 = second_a + second_b
    return (sum_1, sum_2)
