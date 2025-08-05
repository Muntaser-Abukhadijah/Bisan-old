json.extract! article, :id, :title, :author, :date, :category, :url, :image_url, :content, :created_at, :updated_at
json.url article_url(article, format: :json)
