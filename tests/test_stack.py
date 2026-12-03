import pytest

from algo_pack.structures.stack import Stack


def test_push():
    stack = Stack()
    stack.push(10)

    assert len(stack) == 1
    assert bool(stack) is True


def test_pop():
    stack = Stack()
    stack.push(10)
    stack.push(20)

    assert stack.pop() == 20
    assert stack.pop() == 10
    assert len(stack) == 0


def test_peek():
    stack = Stack()
    stack.push(10)
    stack.push(20)

    assert stack.peek() == 20
    assert len(stack) == 2


def test_empty_stack():
    stack = Stack()

    assert len(stack) == 0
    assert bool(stack) is False


def test_pop_empty_stack():
    stack = Stack()

    with pytest.raises(IndexError):
        stack.pop()


def test_peek_empty_stack():
    stack = Stack()

    with pytest.raises(IndexError):
        stack.peek()