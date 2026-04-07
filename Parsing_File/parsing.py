"""Configuration file parsing and validation module."""
required_keys = ["WIDTH", "HEIGHT", "ENTRY", "EXIT",
                 "PERFECT", "OUTPUT_FILE", "SEED"]
files = ["Makefile", "main.py", "config.txt", "Maze/",
         "display/", "Parsing_File/", ".venv/"]


def parsing_file(file_path: str) -> dict:
    """Parse and validate configuration file."""
    data = data_read(file_path)
    if not data:
        return {}
    return data


def data_read(file_path: str) -> dict:
    """Read configuration key-value pairs from file."""
    data: dict = {}
    try:
        with open(file_path, 'r') as f:
            for line in f:
                if '=' not in line:
                    continue
                key = line.split('=')[0].strip()
                if key in required_keys:
                    tmp = line.split('=')[1].strip()
                    try:
                        if not tmp:
                            raise ValueError("None parameter")
                        checker(key, tmp, data)
                    except Exception as e:
                        print(f"Error parsing line: {line.strip()} - {e}")
                        return {}
    except Exception as e:
        print(f"{e}")
        return {}
    if data:
        try:
            parse_coordinta(data)
        except ValueError as e:
            print(f"configuration error: {e}")
            return {}
    return data


def parse_coordinta(data: dict) -> bool:
    """Validate maze configuration parameters and coordinates."""
    for key in required_keys:
        if key not in data and key != "SEED":
            raise ValueError(f"Missing required key: {key}")
    width = data["WIDTH"]
    height = data["HEIGHT"]
    entry = data["ENTRY"]
    exit_pos = data["EXIT"]

    # Validate entry and exit are tuples with 2 elements
    if not isinstance(entry, tuple) or len(entry) != 2:
        raise ValueError(f"ENTRY must be a tuple of (x, y), got: {entry}")
    if not isinstance(exit_pos, tuple) or len(exit_pos) != 2:
        raise ValueError(f"EXIT must be a tuple of (x, y), got: {exit_pos}")

    entry_x, entry_y = entry
    exit_x, exit_y = exit_pos

    # Validate coordinates are within bounds
    if not (0 <= entry_x < width and 0 <= entry_y < height):
        raise ValueError(f"ENTRY {entry} is out of maze bounds "
                         f"(0-{width-1}, 0-{height-1})")

    if not (0 <= exit_x < width and 0 <= exit_y < height):
        raise ValueError(f"EXIT {exit_pos} is out of maze bounds "
                         f"(0-{width-1}, 0-{height-1})")

    # Validate entry and exit are different
    if entry == exit_pos:
        raise ValueError(f"ENTRY and EXIT must be different. Both are {entry}")

    PATTERN_WIDTH = 7
    PATTERN_HEIGHT = 5

    if width < PATTERN_WIDTH or height < PATTERN_HEIGHT:
        raise ValueError(
            "Maze too small for '42' pattern. Minimum size: " +
            f"{PATTERN_WIDTH}×{PATTERN_HEIGHT}, got: {width}×{height}")

    # NEW: Check if ENTRY/EXIT are not in the "42" pattern zone
    pattern_start_y = height // 2 - (PATTERN_HEIGHT // 2)
    pattern_start_x = width // 2 - (PATTERN_WIDTH // 2)
    pattern_end_y = pattern_start_y + PATTERN_HEIGHT
    pattern_end_x = pattern_start_x + PATTERN_WIDTH

    entry_in_42 = (pattern_start_x <= entry_x < pattern_end_x and
                   pattern_start_y <= entry_y < pattern_end_y)
    exit_in_42 = (pattern_start_x <= exit_x < pattern_end_x and
                  pattern_start_y <= exit_y < pattern_end_y)

    if entry_in_42:
        raise ValueError(f"ENTRY {entry} cannot be "
                         "inside the '42' pattern zone")
    if exit_in_42:
        raise ValueError(f"EXIT {exit_pos} cannot be"
                         "inside the '42' pattern zone")

    return True


def checker(key: str, tmp: str, data: dict) -> None:
    if key == "WIDTH" or key == "HEIGHT":
        tmp_int = int(tmp)
        if tmp_int <= 0:
            raise ValueError(f"{key} must be greater than 0")
        data[key] = tmp_int
    elif key == "ENTRY" or key == "EXIT":
        if ',' not in tmp:
            raise ValueError(f"{key} must be in format 'x,y', got: {tmp}")
        try:
            coords = tuple(map(int, tmp.split(',')))
        except ValueError:
            raise ValueError(f"{key} coordinates must be integers, got: {tmp}")
        if len(coords) != 2:
            raise ValueError(
                f"{key} must have exactly 2 coordinates (x,y), got: {tmp}")

        x, y = coords
        if x < 0 or y < 0:
            raise ValueError(
                f"{key} coordinates cannot be negative, got: ({x}, {y})")

        data[key] = coords
    elif key == "PERFECT":
        tmp = tmp.lower()
        if tmp not in ["true", "false"]:
            raise KeyError(f"Unknown Perfect: {tmp}")
        tmp_bool = (tmp == "true")
        data[key] = tmp_bool

    elif key == "OUTPUT_FILE":
        if not tmp.endswith('.txt'):
            raise ValueError(
                f"Output file must be a .txt file, got: {tmp}")
        data[key] = tmp
    elif key == "SEED":
        if tmp.lower() is None:
            data[key] = None
        else:
            data[key] = int(tmp)
    else:
        raise ValueError(f"Unknown key: {key}")
