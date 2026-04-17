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
def build_beta_items() -> list[str]:
    return [
        "write short note",
        "rename draft",
        "archive copy",
    ]


def beta_preview(items: list[str]) -> str:
    return ", ".join(items)


def beta_last_item(items: list[str]) -> str:
    return items[-1]


def beta_demo() -> None:
    beta_items = build_beta_items()
    print_items("Beta demo", beta_items)
    print(f"Beta preview: {beta_preview(beta_items)}")
    print(f"Beta last item: {beta_last_item(beta_items)}")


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
