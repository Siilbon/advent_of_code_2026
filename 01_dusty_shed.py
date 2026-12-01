# %%
from pathlib import Path
from collections import Counter

# %%
test_input = Path("data/day01/test_input.txt")
input = Path("data/day01/input.txt")

with open(input) as f:
    nums = [int(line) for line in f if line.strip()]

counts = Counter(nums)


def mult_most_freq(counter, n=3, least=False):
    if least:
        frequent = counter.most_common()[-n:]
    else:
        frequent = counter.most_common()[:n]
    keys = [item[0] for item in frequent]
    product = 1
    for key in keys:
        product *= key

    return product


print(f"Part 1: {mult_most_freq(counter=counts, n=3)}")


# %% Part 2
print(f"Part 2: {mult_most_freq(counter=counts, n=3, least=True)}")
