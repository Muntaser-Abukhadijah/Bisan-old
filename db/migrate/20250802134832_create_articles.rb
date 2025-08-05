class CreateArticles < ActiveRecord::Migration[8.0]
  def change
    create_table :articles do |t|
      t.string :title
      t.string :author
      t.date :date
      t.string :category
      t.string :url
      t.string :image_url
      t.text :content

      t.timestamps
    end
  end
end
