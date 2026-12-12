'''
Q2. Create a class with the following attributes: 
• title 
• author 
• list of reviews 
And add methods to: 
• add a new review 
• count reviews 
• display all reviews
'''

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.review_count = 0   
        self.review = {}
        print("Book Added Successfully!")

    def new_review(self, name_of_review_provider, rating, review):
        data = {
            "name": name_of_review_provider,
            "review": review,
            "rating": rating
        }
        self.review_count += 1
        self.review[self.review_count] = data
        print("Review Saved Successfully!")

    def count(self):
        print(f"{self.title} has Total {self.review_count} Reviews")

    def all_review(self):
        print(f"\nBook Title: {self.title}")
        print('-' * 140)
        print(f"{'S.R.':<5} {'Name of Review Provider':<25} {'Rating':<8} {'Review':<100}")
        print('-' * 140)
        
        for sr_no, data in self.review.items():
            print(f"{sr_no:<5} {data['name']:<25} {data['rating']:<8} {data['review']:<100}")

b1 = Book("Computer_Fundamental", "Dr. S.K. Verma")
b1.new_review("Abhishek", 5, "Best Book for Computer Science")
b1.new_review("Mohit", 4.6, "Computer Science Good Book")

b1.count()
b1.all_review()