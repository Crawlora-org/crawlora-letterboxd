require_relative "lib/crawlora/letterboxd/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-letterboxd"
  spec.version = Crawlora::Letterboxd::VERSION
  spec.summary = "Letterboxd API client for Crawlora (21 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Letterboxd API. Access film discovery, ratings and reviews, public member activity, lists, and people. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-letterboxd", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-letterboxd/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
