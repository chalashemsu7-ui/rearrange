def rearrange_name(name):
    """Rearrange a name from Last, First to First Last."""

    if not isinstance(name, str):
        raise TypeError("Name must be a string")

    if "," not in name:
        return name.strip()

    last_name, first_name = name.split(",", 1)

    return first_name.strip() + " " + last_name.strip()


if __name__ == "__main__":
    print(rearrange_name("Kale, Blue"))
    print(rearrange_name("Smith, John"))
    print(rearrange_name("Abebe, Ahmed"))
