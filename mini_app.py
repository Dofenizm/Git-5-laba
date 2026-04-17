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
def build_alpha_items() -> list[str]:
    return [
        "open project",
        "run smoke test",
        "check pending notes",
    ]


def alpha_focus_item(items: list[str]) -> str:
    return items[0]


def alpha_summary(items: list[str]) -> str:
    return f"Alpha total tasks: {len(items)}"


def alpha_demo() -> None:
    alpha_items = build_alpha_items()
    print_items("Alpha demo", alpha_items)
    print(f"Alpha focus: {alpha_focus_item(alpha_items)}")
    print(alpha_summary(alpha_items))


# ===== BRANCH BETA AREA =====
def beta_demo() -> None:
    beta_items = ["beta slot is ready"]
    print_items("Beta demo", beta_items)


# ===== BRANCH GAMMA AREA =====
def gamma_demo() -> None:
    gamma_items = ["gamma slot is ready"]
    print_items("Gamma demo", gamma_items)


def main() -> None:
    print_title("Mini Python App")
    alpha_demo()
    beta_demo()
    gamma_demo()


if __name__ == "__main__":
    main()
