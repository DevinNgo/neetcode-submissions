class TextProcessor:
    # Implement method overloading for format_text method
    def format_text(self, a: str) -> None:
        print(upper(a))

    def format_text(self, *a: str) -> None:
        print(a+a)



# Don't modify the code below
processor = TextProcessor()
print(processor.format_text("hello"))
print(processor.format_text("hello", "world"))
