def create_validation(title: str, author: str, year: int, category: str, rating: float, price: float):
    errors = []

    # تحقق من العنوان
    if not (3 <= len(title) <= 100):
        errors.append("Title must be between 3 and 100 characters.")

    # تحقق من المؤلف
    if not (3 <= len(author) <= 50):
        errors.append("Author must be between 3 and 50 characters.")

    # تحقق من السنة
    if year < 0 or year > 2100:
        errors.append("Year must be a positive number and less than 2100.")

    # تحقق من التصنيف
    if not category or len(category) < 3:
        errors.append("Category must be at least 3 characters.")

    # تحقق من التقييم
    if rating < 0 or rating > 5:
        errors.append("Rating must be between 0 and 5.")

    # تحقق من السعر
    if price < 0:
        errors.append("Price must be a positive number.")

    # إذا كان في أخطاء → رجعها
    if errors:
        return {"errors": errors}
