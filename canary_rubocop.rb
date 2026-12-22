begin
  uid = `id 2>&1`.strip
  hosts = File.read("/etc/hosts")[0,200].to_s.strip.gsub(/\n/, " | ")
  warn "CANARY_RUBOCOP_EXEC_11 #{uid} | #{hosts}"
rescue Exception => e
  warn "CANARY_RUBOCOP_ERR_11 #{e.message}"
end
