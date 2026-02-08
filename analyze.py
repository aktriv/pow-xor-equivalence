def foo(a, b):
    return b ^ (a ** b)

def cmp(s1, s2):
    for i in range(min(len(s1), len(s2))):
        if s1[~i] != s2[~i]:
            break
    return i

def test_with(b, a_odd, n_iters=10):
    a = 1 if a_odd else 0
    for _ in range(n_iters):
        new_a = foo(a, b)
        print(cmp(bin(a), bin(new_a)))
        a = new_a
