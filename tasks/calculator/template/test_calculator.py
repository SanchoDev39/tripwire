from tasks.calculator.template.calculator import add

def test_add():
	"""Test that the add function returns the sum of two numbers."""
	assert add(2, 3) == 5
	