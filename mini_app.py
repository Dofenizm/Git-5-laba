"""Single-file demo app with isolated sections for independent branches."""


def print_title(title: str) -> None:
    line = "=" * len(title)
    print(line)
    print(title)
    print(line)


def print_items(name: str, items: list[str]) -> None:
    print(f"\n{name}:")
    for index, item in enumerate(items, start=1):
        print(f"{index}. {item}")


# ===== BRANCH ALPHA AREA =====
def alpha_demo() -> None:
    alpha_items = ["alpha slot is ready"]
    print_items("Alpha demo", alpha_items)


# ===== BRANCH BETA AREA =====
def beta_demo() -> None:
    beta_items = ["beta slot is ready"]
    print_items("Beta demo", beta_items)


# ===== BRANCH GAMMA AREA =====
def build_gamma_items() -> list[str]:
    return [
        "start timer",
        "take short break",
        "stop timer",
    ]


def gamma_summary(items: list[str]) -> str:
    return f"Gamma steps: {len(items)}"


def gamma_first_step(items: list[str]) -> str:
    return items[0]


def gamma_demo() -> None:
    gamma_items = build_gamma_items()
    print_items("Gamma demo", gamma_items)
    print(f"Gamma first step: {gamma_first_step(gamma_items)}")
    print(gamma_summary(gamma_items))


def main() -> None:
    print_title("Mini Python App")
    alpha_demo()
    beta_demo()
    gamma_demo()


if __name__ == "__main__":
    main()
