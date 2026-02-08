import argparse

def inf_seq(limit=None):
    if limit is None:
        while True:
            yield
    else:
        for _ in range(limit):
            yield

def pow2seq(*, init=1, limit=None):
    n = init
    while (limit == None or n < limit):
        yield n
        n <<= 1

def solve_for_a(b, n):
    if b == 0:
        if n == 1:
            yield 0
        else:
            yield 1
    elif b % 2 == 0:
        even_a = 0
        while (new_a := b ^ pow(even_a, b, n)) != even_a:
            even_a = new_a
        odd_a = 1
        while (new_a := b ^ pow(odd_a, b, n)) != odd_a:
            odd_a = new_a
        yield from [min(odd_a, even_a), max(odd_a, even_a)]

def solve_for_b(a, n):
    if n == 1:
        yield 0
    elif a % 2:
        b = 0
        while (new_b := a ^ pow(a, b, n)) != b:
            b = new_b
        yield b
    else:
        l = []
        if pow(a, a, n) == 0:
            l.append(a)
        apow = 1
        a2 = pow(a, 2, n)
        for b in range(0, n.bit_length() - 1, 2):
            if b != a and apow == a ^ b:
                l.append(b)
            apow = (a2 * apow) % n
        yield from l

def solve_for_n(a, b):
    if b % 2:
        return []
    elif a == 0 and b == 0:
        yield 1
    elif a == 1 and b == 0:
        for n in pow2seq(init=2):
            yield n
    else:
        for n in pow2seq(limit=a ** b + 1):
            if max(a, b) < n and pow(a, b, n) == a ^ b:
                yield n

# return a list of all tuples (a, b, n) that satisfy
#   a XOR b = a POW b  (MOD n)
# with the values provided.
def run(a=None, b=None, n=None):
    if a != None and b != None and n != None:
        if pow(a, b, n) == a ^ b:
            yield (a, b, n)
    elif a != None and b != None:
        for n in solve_for_n(a, b):
            yield (a, b, n)
    elif a != None and n != None:
        for b in solve_for_b(a, n):
            yield (a, b, n)
    elif b != None and n != None:
        for a in solve_for_a(b, n):
            yield (a, b, n)
    elif a != None:
        raise Exception("TODO: -a")
    elif b != None:
        if b == 0:
            yield (0, 0, 1)
            for n in pow2seq(init=2):
                yield (1, 0, n)
        elif b % 2 == 0:
            for n in pow2seq():
                for a in solve_for_a(b, n):
                    yield (a, b, n)
    elif n != None:
        for a in range(n):
            for b in solve_for_b(a, n):
                yield (a, b, n)
    else:
        for n in pow2seq():
            for a in range(n):
                for b in solve_for_b(a, n):
                    yield (a, b, n)

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Find all solutions to `a XOR b = a POW b  (MOD n)`.")
    parser.add_argument("-a", type=int, help="base/LHS of XOR")
    parser.add_argument("-b", type=int, help="exponent/RHS of XOR")
    n_group = parser.add_mutually_exclusive_group()
    n_group.add_argument("-n", type=int, help="modulus")
    n_group.add_argument("-log2n", type=int, help="log2(modulus)")
    parser.add_argument("--streaming", help="streaming mode", action="store_true")
    parser.add_argument("--limit", type=int, help="maximum number of results")

    args = parser.parse_args()
    a, b, n = args.a, args.b, args.n
    if args.log2n != None:
        if not (args.log2n >= 0):
            parser.error(f"argument 'log2n': must be non-negative")
        n = 1 << args.log2n
    if n != None:
        if not (n >= 0 and n.bit_count() == 1):
            parser.error(f"argument 'n': must be power of 2, got {n}")
        if a != None and not (0 <= a < n):
            parser.error(f"argument 'a': must be in [0, n), got a={a}, n={n}")
        if b != None and not (0 <= b < n):
            parser.error(f"argument 'b': must be in [0, n), got b={b}, n={n}")

    if args.streaming:
        for (a, b, n), _ in zip(run(a=a, b=b, n=n), inf_seq(args.limit)):
            print(a, b, n)
    else:
        if n == None and a in [None, 1] and b in [None, 0]:
            parser.error("provided arguments would cause infinite output which is disallowed except in streaming mode")

        l = list(abn for abn, _ in zip(run(a=a, b=b, n=n), inf_seq(args.limit)))
        az, bz, nz = 1, 1, 1
        for a, b, n in l:
            az, bz, nz = max(az, len(str(a))), max(bz, len(str(b))), max(nz, len(str(n)))
        print(f"| {'a':<{az}} | {'b':<{bz}} | {'n':<{nz}} |")
        print(f"|-{'-'*az}-+-{'-'*bz}-+-{'-'*nz}-|")
        for a, b, n in l:
            print(f"| {a:<{az}} | {b:<{bz}} | {n:<{nz}} |")

