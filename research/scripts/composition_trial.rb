# Build three comparable pages without writing to the installed design system.
require "fileutils"
require "tmpdir"
require "yaml"
require "json"

theme = File.expand_path("../..", __dir__)
example = File.join(theme, "exampleSite")
output = Dir.mktmpdir("balevikit-trial-")
Dir.mktmpdir("balevikit-source-") do |tmp|
  site = File.join(tmp, "site")
  Dir.mkdir(site)
  %w[assets content data layouts hugo.toml hugo_stats.json package.json].each do |file|
    FileUtils.cp_r(File.join(example, file), site)
  end
  File.symlink(File.join(example, "node_modules"), File.join(site, "node_modules"))
  config = File.join(site, "hugo.toml")
  File.write(config, File.read(config).sub("themesDir = '../..'", "themesDir = #{File.dirname(theme).to_json}"))
  input = File.read(File.join(site, "content/landingsside.md")).split(/^---\s*$/, 3).fetch(1)
  key = {}
  %w[standard referanse overgang].shuffle.each_with_index do |variant,i|
    page = YAML.safe_load(input)
    tasks, steps, facts, close = page.fetch("sections")
    abort "Review the example page before using this trial" unless [tasks,steps,facts,close].map { |s| s["pattern"] } == %w[oppgaver steg fakta handling]
    case variant
    when "standard"
      tasks.delete("variant")
    when "overgang"
      page["sections"] = [tasks, facts, steps, close]
    end
    slug = "side-#{i+1}"
    key[slug] = variant
    File.write(File.join(site,"content",slug+".md"), YAML.dump(page)+"---\n")
  end
  Dir.chdir(site) do
    system("npm","run","build","--","--destination",output, exception:true)
    system("python3", File.join(example,"tests/check.py"), output, exception:true)
  end
  File.write(output+".json", JSON.pretty_generate(key))
end
puts "Forhåndsvisning: #{output}  Fasit utenfor nettstedet: #{output}.json"
