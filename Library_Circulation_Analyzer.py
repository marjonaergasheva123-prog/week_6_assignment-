def calculate_annualized_checkouts(book_tuple):
    total_checkouts=book_tuple[3]
    pub_year=book_tuple[2]
    since_pub_year = 2024 - pub_year
    if since_pub_year == 0:
        return total_checkouts
    else:
        return total_checkouts/since_pub_year

def find_most_popular_book(library_data):
      highest_annualized_checkouts=0
      popular_book_id=''
      for i in library_data:
         
         book_id=i[0]
         annualized_checkouts=calculate_annualized_checkouts(i)
         if annualized_checkouts>highest_annualized_checkouts:
              highest_annualized_checkouts=annualized_checkouts
              popular_book_id=book_id
         elif  annualized_checkouts ==highest_annualized_checkouts:
              if book_id < popular_book_id:
                popular_book_id = book_id
                
      return popular_book_id
         
def get_books_in_genre(library_data, genre_name):
     result_ids = []
     for i in library_data:
        genre = i[1]
        book_id = i[0] 
        if genre == genre_name:
            result_ids.append(book_id)
            
     result_ids.sort()
     return result_ids

def get_genre_circulation_summary(library_data):
    unique_genres = []
    genre_summary = []

    for r in range(len(library_data)):
        genre = library_data[r][1]
        if genre not in unique_genres:
            unique_genres.append(genre)

    for k in unique_genres:
        total_checkouts_by_genre = 0
        for book in library_data:
            if k == book[1]:
                total_checkouts_by_genre+=book[3]
        genre_summary.append((k, total_checkouts_by_genre))
    return genre_summary
    

def analyze_library(library_data):
    most_popular_book_id = find_most_popular_book(library_data)
    fantasy_book_ids = get_books_in_genre(library_data, 'Fantasy')
    genre_summary = get_genre_circulation_summary(library_data)
    
    return (most_popular_book_id, fantasy_book_ids, genre_summary)

library_data = [
    ('B101', 'Fantasy', 2001, 506), 
    ('B205', 'Sci-Fi', 1999, 600), 
    ('B102', 'Fantasy', 2015, 207), 
    ('B301', 'Mystery', 2020, 100), 
    ('B206', 'Sci-Fi', 2018, 144) 
]

print(analyze_library(library_data))