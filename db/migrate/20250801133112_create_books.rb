class CreateBooks < ActiveRecord::Migration[8.0]
  def change
    create_table :books do |t|
      t.string :title
      t.string :author
      t.text :description
      t.date :published_on
      t.string :file_url
      t.string :slug
      t.boolean :published

      t.timestamps
    end
  end
end
