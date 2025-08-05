namespace :import do
  desc "Import articles from JSON files"
  task articles: :environment do
    Dir.glob("metras/*.json") do |file_path|
      data = JSON.parse(File.read(file_path))

      parsed_date = nil
      begin
        parsed_date = Date.parse(data["date"])
      rescue
        parsed_date = nil
      end
      Article.find_or_create_by!(
        title:     data["title"],
        author:    data["author"],
        date:      parsed_date,
        category:  data["category"],
        url:       data["url"],
        image_url: data["image_url"],
        content:   data["content"]
      )
    end

    puts "✅ Articles imported successfully!"
  end
end
