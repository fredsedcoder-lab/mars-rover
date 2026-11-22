#!/usr/bin/env python3
"""
Mars Rover Kata Implementation
A simple terminal program to simulate a rover on a 2D grid.
"""


class MarsRover:
    """Rover that can move on a grid and execute commands."""

    DIRECTIONS = ['N', 'E', 'S', 'W']
    DIRECTION_VECTORS = {
        'N': (0, 1),
        'E': (1, 0),
        'S': (0, -1),
        'W': (-1, 0),
    }

    def __init__(self, position_str):
        """Initialize rover from a position string like '1 2 N'."""
        parts = position_str.strip().split()
        if len(parts) != 3:
            raise ValueError(f"Invalid position format: {position_str}")
        try:
            self.x = int(parts[0])
            self.y = int(parts[1])
        except ValueError:
            raise ValueError(f"Coordinates must be integers: {parts[0]}, {parts[1]}")

        self.direction = parts[2]
        if self.direction not in self.DIRECTIONS:
            raise ValueError(f"Invalid direction: {self.direction}. Must be one of {self.DIRECTIONS}")

    def turn_left(self):
        """Turn 90 degrees to the left."""
        current_index = self.DIRECTIONS.index(self.direction)
        self.direction = self.DIRECTIONS[(current_index - 1) % 4]

    def turn_right(self):
        """Turn 90 degrees to the right."""
        current_index = self.DIRECTIONS.index(self.direction)
        self.direction = self.DIRECTIONS[(current_index + 1) % 4]

    def move_forward(self):
        """Move one step forward in the current direction."""
        dx, dy = self.DIRECTION_VECTORS[self.direction]
        self.x += dx
        self.y += dy

    def execute_commands(self, commands):
        """Execute a string of commands (L, R, M)."""
        for cmd in commands:
            if cmd == 'L':
                self.turn_left()
            elif cmd == 'R':
                self.turn_right()
            elif cmd == 'M':
                self.move_forward()
            elif cmd.strip():  # Non-whitespace, invalid command
                raise ValueError(f"Invalid command: {cmd}")

    def __str__(self):
        """Return the rover state as a string."""
        return f"{self.x} {self.y} {self.direction}"


def main():
    """Interactive rover control program."""
    print("=" * 50)
    print("Mars Rover Control System")
    print("=" * 50)
    print()

    try:
        # Get initial position
        while True:
            position_input = input("Enter rover position (e.g., '1 2 N'): ").strip()
            if position_input:
                try:
                    rover = MarsRover(position_input)
                    break
                except ValueError as e:
                    print(f"Error: {e}")
                    print()
            else:
                print("Position cannot be empty.")
                print()

        print(f"Rover initialized at: {rover}")
        print()

        # Command loop
        while True:
            commands_input = input("Enter commands (L/R/M) or 'q' to quit: ").strip()

            if commands_input.lower() == 'q':
                print("Exiting rover control system.")
                break

            if not commands_input:
                print("No commands entered.")
                print()
                continue

            try:
                rover.execute_commands(commands_input)
                print(f"Rover position: {rover}")
                print()
            except ValueError as e:
                print(f"Error: {e}")
                print()

    except KeyboardInterrupt:
        print("\n\nRover control system terminated.")
    except EOFError:
        print("\n\nRover control system terminated.")


if __name__ == '__main__':
    main()
