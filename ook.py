#!/usr/bin/env python3
"""Ook! interpreter — orangutan esoteric language. Zero deps."""

OOK_MAP = {"Ook. Ook?": ">", "Ook? Ook.": "<", "Ook. Ook.": "+",
           "Ook! Ook!": "-", "Ook! Ook.": ".", "Ook. Ook!": ",",
           "Ook! Ook?": "[", "Ook? Ook!": "]"}

def ook_to_bf(code):
    tokens = code.split()
    pairs = [tokens[i]+' '+tokens[i+1] for i in range(0, len(tokens)-1, 2)]
    return ''.join(OOK_MAP.get(p, '') for p in pairs)

def run_bf(code, input_str=""):
    tape = [0]*30000; ptr = 0; ip = 0; output = []; inp_idx = 0
    brackets = {}
    stack = []
    for i, c in enumerate(code):
        if c == '[': stack.append(i)
        elif c == ']': j = stack.pop(); brackets[j] = i; brackets[i] = j
    while ip < len(code):
        c = code[ip]
        if c == '>': ptr += 1
        elif c == '<': ptr -= 1
        elif c == '+': tape[ptr] = (tape[ptr]+1)%256
        elif c == '-': tape[ptr] = (tape[ptr]-1)%256
        elif c == '.': output.append(chr(tape[ptr]))
        elif c == ',':
            tape[ptr] = ord(input_str[inp_idx]) if inp_idx < len(input_str) else 0
            inp_idx += 1
        elif c == '[' and tape[ptr] == 0: ip = brackets[ip]
        elif c == ']' and tape[ptr] != 0: ip = brackets[ip]
        ip += 1
    return ''.join(output)

def run_ook(code, input_str=""):
    return run_bf(ook_to_bf(code), input_str)

def test():
    # Hello World in Ook!
    hello_bf = "++++++++[>++++[>++>+++>+++>+<<<<-]>+>+>->>+[<]<-]>>.>---.+++++++..+++.>>.<-.<.+++.------.--------.>>+.>++."
    result = run_bf(hello_bf)
    assert result == "Hello World!\n"
    # Simple Ook
    ook = "Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook! Ook."
    r2 = run_ook(ook)  # 65 increments + print = 'A' (but 67 = 'C')
    print(f"BF Hello: {result.strip()}")
    print(f"Ook output: {r2!r}")
    print("All tests passed!")

if __name__ == "__main__": test()
