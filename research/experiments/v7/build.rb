#!/usr/bin/env ruby
require "date"
require "fileutils"
require "open3"
require "pathname"
require "tmpdir"
require "yaml"

ROOT = Pathname.new(__dir__).join("../..").realpath
OUTPUT = Pathname.new(__dir__).join("public")
THEME = ROOT.parent
THEME_REVISION = "77b71958ca7e05223a15b09c2ea75e60f1127cea"
SITES = {
  "jostedal-a" => ["hugo-jostedal-industrier.no", 1321],
  "jostedal-b" => ["hugo-jostedal-industrier.no", 1322],
  "royrvik" => ["hugo-royrvik-bygg-og-betong", 1323]
}.freeze

def read_page(path)
  header, body = path.read.match(/\A---\r?\n(.*?)\r?\n---(?:\r?\n|\z)(.*)\z/m).captures
  [YAML.safe_load(header, permitted_classes: [Date, Time]), body]
end

def write_page(path, header, body = "")
  path.dirname.mkpath
  path.write("#{YAML.dump(header)}---\n#{body}")
end

def section(page, id)
  page.fetch("sections").find { |item| item["id"] == id } || raise("Missing section #{id}")
end

def action(label, url)
  {"label" => label, "url" => url}
end

def build_jostedal(content, variant)
  catalogue = content.join("produkta-vare")
  %w[nn en].each do |lang|
    english = lang == "en"
    contact_path = english ? "/en/contact/" : "/kontakt/"
    home_path = content.join("_index.#{lang}.md")
    index_path = catalogue.join("_index.#{lang}.md")
    contact, contact_body = read_page(content.join("kontakt.#{lang}.md"))
    home, home_body = read_page(home_path)
    index, index_body = read_page(index_path)
    categories = section(home, "produkta")
    category_sections = catalogue.children.select(&:directory?).to_h do |dir|
      category, = read_page(dir.join("_index.#{lang}.md"))
      prefix = english ? "/en/" : "/"
      [prefix + category.fetch("url"), category]
    end

    if variant == "a"
      home.fetch("opening").fetch("primary")["url"] = "#produkta"
      categories.delete("all")
    else
      home.fetch("sections").delete(categories)
      overview_sections = categories.fetch("items").map do |item|
        category = category_sections.fetch(item.fetch("url"))
        group = item.fetch("url").split("/").last
        model_section = category.fetch("sections").find { |entry| entry["id"] == "produkt" }
        models = model_section&.fetch("items", nil)
        rows = models && models.all? { |model| model["url"] } ? models : [item]
        {
          "pattern" => "oppgaver", "variant" => "rows", "id" => group,
          "title" => item.fetch("title"), "description" => item.fetch("description"),
          "tone" => "neutral", "surface" => "default", "items" => rows
        }
      end
      jumps = overview_sections.map { |group| action(group.fetch("title"), "##{group.fetch('id')}") }
      groups = {"pattern" => "lenkenett", "id" => "kategoriar", "title" => english ? "Product groups" : "Produktgrupper", "items" => jumps}
      index["sections"] = [groups, *overview_sections, section(index, "kontakt")]
    end
    write_page(home_path, home, home_body)
    write_page(index_path, index, index_body)

    catalogue.glob("**/*.#{lang}.md").reject { |path| path.basename.to_s.start_with?("_index.") }.each do |product_path|
      product, body = read_page(product_path)
      product_url = product.fetch("url")
      slug = product_url.split("/").drop(1).join("-")
      product_title = product.fetch("title")
      model = product_title[/\AJI-\d+/i] || product_title
      translation = product_path.relative_path_from(catalogue).to_s.delete_suffix(".#{lang}.md")
      enquiry = contact.merge(
        "title" => english ? "Enquire about #{model}" : "Spør om #{model}",
        "description" => english ? product_title : "Du spør om #{product_title}.",
        "url" => "#{contact.fetch('url')}#{slug}/", "translationKey" => "pilot-enquiry-#{translation}",
        "sitemap" => {"disable" => true},
        "email_subject" => "#{contact.fetch('email_subject')} · #{product_title}"
      )
      enquiry_path = content.join("kontakt-#{slug}.#{lang}.md")
      write_page(enquiry_path, enquiry, contact_body)
      destination = "#{contact_path}#{slug}/"
      [product.fetch("opening"), *product.fetch("sections", [])].each do |area|
        %w[primary secondary].each do |key|
          link = area[key]
          link["url"] = destination if link && link["url"] == contact_path
        end
      end
      write_page(product_path, product, body)
    end
  end
end

def build_royrvik(content)
  home_path = content.join("_index.nn.md")
  services_path = content.join("tenester.md")
  contact_path = content.join("kontakt.md")
  home, home_body = read_page(home_path)
  services, services_body = read_page(services_path)
  contact, contact_body = read_page(contact_path)
  contact_body = contact_body.sub(/^E-postadresse kjem så snart kunden har stadfesta.*\n?/, "")
  phone = action("Ring 57 69 65 60", "tel:+4757696560")
  contact.fetch("opening")["primary"] = phone
  info = section(contact, "ring")
  info.replace("pattern" => "lenkenett", "id" => "opningstider", "title" => "Opningstider",
               "description" => "Måndag–fredag 07.00–15.30.", "items" => [info.fetch("secondary")])
  service_ids = {"Nybygg" => "nybygg", "Tilbygg og rehabilitering" => "tilbygg-og-rehabilitering", "Betongarbeid" => "betongarbeid"}

  home_services = section(home, "tenester")
  home_services.merge!("pattern" => "oppgaver", "variant" => "rows")
  home_services.fetch("items").each do |item|
    item["url"] = "/tenester/##{service_ids.fetch(item.fetch('title'))}"
  end
  home.fetch("opening")["primary"] = action("Vel fagområde", "#tenester")
  home.fetch("opening")["secondary"] = phone
  home_contact = section(home, "kontakt")
  home_contact["description"] = "Ring oss på 57 69 65 60, så tek me ein uforpliktande prat om kva du treng."
  home_contact["secondary"] = action("Sjå kontaktinformasjon", "/kontakt/")

  choices = section(services, "fagomrade").fetch("items")
  jumps = choices.map { |item| action(item.fetch("title"), "##{service_ids.fetch(item.fetch('title'))}") }
  navigation = {"pattern" => "lenkenett", "id" => "fagomrade", "title" => "Fagområda våre", "items" => jumps}
  details = choices.map do |item|
    title = item.fetch("title")
    id = service_ids.fetch(title)
    enquiry = contact.merge(
      "title" => "Ta kontakt om #{title.downcase}", "url" => "kontakt/#{id}/",
      "description" => "Ring 57 69 65 60 for ein prat om #{title.downcase} i Vik og Sogn.",
      "sitemap" => {"disable" => true}
    )
    write_page(content.join("kontakt-#{id}.nn.md"), enquiry, contact_body)
    {"pattern" => "lenkenett", "id" => id, "title" => title,
     "description" => item.fetch("description"), "tone" => "neutral", "surface" => "default",
     "items" => [action("Ta kontakt om #{title.downcase}", "/kontakt/#{id}/")]}
  end
  services["sections"] = [navigation, *details, *services.fetch("sections").drop(1)]
  services.fetch("opening")["primary"] = action("Vel fagområde", "#fagomrade")
  section(services, "kontakt")["primary"] = action("Sjå kontaktinformasjon", "/kontakt/")
  section(services, "sporsmal").fetch("items").last["answer"] = "Ring oss og skildr prosjektet kort, så svarer me med kva me kan gjere."
  contact["description"] = "Ring 57 69 65 60. Me svarer på kvardagar og tek ein uforpliktande prat om prosjektet ditt."

  write_page(home_path, home, home_body)
  write_page(services_path, services, services_body)
  write_page(contact_path, contact, contact_body)
end

selected = ARGV.empty? ? SITES.keys : ARGV
abort("Usage: ruby experiments/v7/build.rb [#{SITES.keys.join(' | ')}]") unless selected.all? { |name| SITES.key?(name) }
OUTPUT.mkpath

Dir.mktmpdir("balevikit-v7-") do |workspace|
  workspace = Pathname.new(workspace)
  theme_dir = workspace.join("themes", "balevikit-designsystemet")
  theme_dir.mkpath
  statuses = Open3.pipeline(["git", "-C", THEME.to_s, "archive", THEME_REVISION], ["tar", "-xf", "-", "-C", theme_dir.to_s])
  abort("Could not export Balevikit at #{THEME_REVISION}") unless statuses.all?(&:success?)

  selected.each do |name|
    customer, port = SITES.fetch(name)
    source = THEME.parent.join(customer)
    draft = workspace.join(name)
    draft.mkpath
    %w[assets content layouts static data hugo.toml hugo_stats.json package.json].each do |entry|
      path = source.join(entry)
      FileUtils.cp_r(path, draft) if path.exist?
    end
    FileUtils.ln_s(source.join("node_modules").realpath, draft.join("node_modules"))
    FileUtils.ln_s(theme_dir.parent, draft.join("themes"))
    content = draft.join("content")
    name == "royrvik" ? build_royrvik(content) : build_jostedal(content, name[-1])
    if name.start_with?("jostedal-")
      contact_layout = draft.join("layouts", "kontakt.html")
      text = contact_layout.read
      contact_layout.write(text.sub(/^        <div class="mt-8 overflow-hidden rounded-lg border border-current\/15">\n          <iframe\b.*?<\/iframe>\n        <\/div>\n/m, ""))
    end

    destination = OUTPUT.join(name)
    built = system("hugo", "--source", draft.to_s, "--destination", destination.to_s,
                   "--baseURL", "http://127.0.0.1:#{port}/", "--noBuildLock", "--cleanDestinationDir")
    abort("Hugo failed for #{name}") unless built
    checker = theme_dir.join("exampleSite/tests/check.py")
    abort("HTML check failed for #{name}") unless system("python3", checker.to_s, destination.to_s)
  end
end
