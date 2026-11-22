#!/usr/bin/env python
"""
Test suite for Mars Rover implementation.
Run with: python test_mars_rover.py
Or with uv: uv run python test_mars_rover.py
"""

import unittest
from mars_rover import MarsRover


class TestMarsRoverInitialization(unittest.TestCase):
    """Test rover initialization."""

    def test_valid_initialization(self):
        """Test rover initializes correctly from valid position string."""
        rover = MarsRover("1 2 N")
        self.assertEqual(rover.x, 1)
        self.assertEqual(rover.y, 2)
        self.assertEqual(rover.direction, 'N')

    def test_string_representation(self):
        """Test rover returns correct string representation."""
        rover = MarsRover("1 2 N")
        self.assertEqual(str(rover), "1 2 N")

    def test_zero_coordinates(self):
        """Test rover can start at origin."""
        rover = MarsRover("0 0 N")
        self.assertEqual(str(rover), "0 0 N")

    def test_negative_coordinates(self):
        """Test rover can have negative coordinates."""
        rover = MarsRover("-5 -10 E")
        self.assertEqual(str(rover), "-5 -10 E")

    def test_invalid_format_missing_parts(self):
        """Test initialization fails with incomplete position string."""
        with self.assertRaises(ValueError):
            MarsRover("1 2")

    def test_invalid_format_too_many_parts(self):
        """Test initialization fails with too many parts."""
        with self.assertRaises(ValueError):
            MarsRover("1 2 N extra")

    def test_invalid_coordinates_non_numeric(self):
        """Test initialization fails with non-numeric coordinates."""
        with self.assertRaises(ValueError):
            MarsRover("A B N")

    def test_invalid_direction(self):
        """Test initialization fails with invalid direction."""
        with self.assertRaises(ValueError):
            MarsRover("1 2 X")

    def test_all_valid_directions(self):
        """Test rover can initialize with all cardinal directions."""
        for direction in ['N', 'E', 'S', 'W']:
            rover = MarsRover(f"0 0 {direction}")
            self.assertEqual(rover.direction, direction)


class TestMarsRoverTurning(unittest.TestCase):
    """Test rover turning operations."""

    def test_turn_left_from_north(self):
        """Test turning left from North faces West."""
        rover = MarsRover("0 0 N")
        rover.turn_left()
        self.assertEqual(rover.direction, 'W')

    def test_turn_right_from_north(self):
        """Test turning right from North faces East."""
        rover = MarsRover("0 0 N")
        rover.turn_right()
        self.assertEqual(rover.direction, 'E')

    def test_full_rotation_left(self):
        """Test four left turns return to original direction."""
        rover = MarsRover("0 0 N")
        rover.execute_commands("LLLL")
        self.assertEqual(rover.direction, 'N')
        self.assertEqual(rover.x, 0)
        self.assertEqual(rover.y, 0)

    def test_full_rotation_right(self):
        """Test four right turns return to original direction."""
        rover = MarsRover("0 0 N")
        rover.execute_commands("RRRR")
        self.assertEqual(rover.direction, 'N')
        self.assertEqual(rover.x, 0)
        self.assertEqual(rover.y, 0)

    def test_all_left_turns(self):
        """Test left turns from all directions."""
        directions = ['N', 'W', 'S', 'E']
        rover = MarsRover("0 0 N")
        for expected in directions:
            self.assertEqual(rover.direction, expected)
            rover.turn_left()


class TestMarsRoverMovement(unittest.TestCase):
    """Test rover movement operations."""

    def test_move_north(self):
        """Test moving north increases y coordinate."""
        rover = MarsRover("0 0 N")
        rover.move_forward()
        self.assertEqual(str(rover), "0 1 N")

    def test_move_south(self):
        """Test moving south decreases y coordinate."""
        rover = MarsRover("0 1 S")
        rover.move_forward()
        self.assertEqual(str(rover), "0 0 S")

    def test_move_east(self):
        """Test moving east increases x coordinate."""
        rover = MarsRover("0 0 E")
        rover.move_forward()
        self.assertEqual(str(rover), "1 0 E")

    def test_move_west(self):
        """Test moving west decreases x coordinate."""
        rover = MarsRover("1 0 W")
        rover.move_forward()
        self.assertEqual(str(rover), "0 0 W")

    def test_sequential_moves(self):
        """Test multiple forward moves in sequence."""
        rover = MarsRover("0 0 N")
        rover.execute_commands("MMM")
        self.assertEqual(str(rover), "0 3 N")

    def test_move_does_not_affect_direction(self):
        """Test movement does not change direction."""
        rover = MarsRover("1 2 N")
        rover.move_forward()
        self.assertEqual(rover.direction, 'N')


class TestMarsRoverCommands(unittest.TestCase):
    """Test command processing."""

    def test_empty_commands(self):
        """Test empty command string does not change rover."""
        rover = MarsRover("1 2 N")
        rover.execute_commands("")
        self.assertEqual(str(rover), "1 2 N")

    def test_commands_with_whitespace(self):
        """Test commands with whitespace are skipped."""
        rover = MarsRover("0 0 N")
        rover.execute_commands("L M R M")
        self.assertEqual(str(rover), "-1 1 N")

    def test_mixed_commands(self):
        """Test complex command sequence."""
        rover = MarsRover("1 2 N")
        rover.execute_commands("LMLMLMLMM")
        self.assertEqual(str(rover), "1 3 N")

    def test_simple_left_move_right_move(self):
        """Test L, M, R, M sequence."""
        rover = MarsRover("0 0 N")
        rover.turn_left()
        rover.move_forward()
        rover.turn_right()
        rover.move_forward()
        self.assertEqual(str(rover), "-1 1 N")

    def test_invalid_command_raises_error(self):
        """Test invalid command raises ValueError."""
        rover = MarsRover("0 0 N")
        with self.assertRaises(ValueError):
            rover.execute_commands("LMX")

    def test_case_sensitive_commands(self):
        """Test commands are case sensitive (lowercase should fail)."""
        rover = MarsRover("0 0 N")
        with self.assertRaises(ValueError):
            rover.execute_commands("lmr")


class TestMarsRoverIOMatrix(unittest.TestCase):
    """Test scenarios from the I/O & Edge-Case Matrix."""

    def test_initialization_scenario(self):
        """Scenario: Initialization - Position '1 2 N'."""
        rover = MarsRover("1 2 N")
        self.assertEqual(str(rover), "1 2 N")
        self.assertEqual(rover.x, 1)
        self.assertEqual(rover.y, 2)

    def test_turn_left_scenario(self):
        """Scenario: Turn left - Rover at (0,0) facing N with command 'L'."""
        rover = MarsRover("0 0 N")
        rover.execute_commands("L")
        self.assertEqual(str(rover), "0 0 W")

    def test_turn_right_scenario(self):
        """Scenario: Turn right - Rover at (0,0) facing N with command 'R'."""
        rover = MarsRover("0 0 N")
        rover.execute_commands("R")
        self.assertEqual(str(rover), "0 0 E")

    def test_move_forward_scenario(self):
        """Scenario: Move forward - Rover at (1,2) facing N with command 'M'."""
        rover = MarsRover("1 2 N")
        rover.execute_commands("M")
        self.assertEqual(str(rover), "1 3 N")

    def test_command_sequence_scenario(self):
        """Scenario: Command sequence - Rover at (1,2) facing N with 'LMLMLMLMM'."""
        rover = MarsRover("1 2 N")
        rover.execute_commands("LMLMLMLMM")
        self.assertEqual(str(rover), "1 3 N")


if __name__ == '__main__':
    unittest.main(verbosity=2)
