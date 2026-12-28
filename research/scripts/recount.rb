# Run with Ruby's standard YAML library. Count at most one hit per site.
require "yaml"
Dir.chdir(File.expand_path("..", __dir__))
pages = Dir["content/patterns/*.md"].reject { |f| File.basename(f).start_with?("_") }.map do |file|
  text = File.read(file).downcase
  [text[/^category: (.+)$/,1].upcase, text, text[/^## flyt\s*\n(.+)$/,1].split(/\s*>\s*/)]
end
rows = ["| Mønster | Område | Treff | Status |","|---|---|---|---|"]
YAML.safe_load(File.read("scripts/patterns.yml")).fetch("patterns").each do |rule|
  scope = rule.fetch("scope")
  eligible = pages.select { |cat,_,_| scope.include?("ALL") || scope.include?(cat) }
  hits = eligible.select do |_,text,flow|
    rule.fetch("match").all? do |key,v|
      case key
      when "regex" then Regexp.new(v).match?(text)
      when "any" then v.any? { |word| text.include?(word) }
      when "all" then v.all? { |word| text.include?(word) }
      when "flow_has" then flow.any? { |s| s.include?(v) }
      when "flow_any" then flow.any? { |s| v.any? { |word| s.include?(word) } }
      when "flow_count_min" then flow.count { |s| v["keys"].any? { |word| s.include?(word) } } >= v["min"]
      when "flow"
        raise v unless v == "task_before_news"
        task = flow.index { |s| s.match?(/service|task|sector|most-visited|popular|quick-links|shortcut/) }
        news = flow.index { |s| s.match?(/news|aktuelt|stories|featured-articles|latest/) }
        task && news && task < news
      else raise key
      end
    end
  end
  groups = hits.group_by(&:first)
  status = if hits.size >= 3 && groups.size > 1
    "Kjerne"
  elsif hits.size >= 3
    "Standard i #{groups.keys.first}"
  else
    "Observasjon"
  end
  rows << "| `#{rule.fetch('id')}` | #{scope.join(', ')} | #{hits.size}/#{eligible.size} | #{status} |"
end
file = "content/recipe.md"
source = File.read(file)
table = rows.join("\n")
puts table
updated = source.sub(/COUNTS:START.*?COUNTS:END/m) { "COUNTS:START\n\n#{table}\n\nCOUNTS:END" }
abort "Missing markers" unless source.include?("COUNTS:START") && source.include?("COUNTS:END")
if ARGV.include?("--write")
  File.write(file,updated)
elsif updated != source
  abort "Run ruby scripts/recount.rb --write"
end
