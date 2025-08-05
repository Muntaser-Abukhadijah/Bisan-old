json.extract! book, :id, :title, :author, :description, :published_on, :file_url, :slug, :published, :created_at, :updated_at
json.url book_url(book, format: :json)
