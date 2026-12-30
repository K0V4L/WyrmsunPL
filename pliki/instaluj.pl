#!/usr/bin/perl
# Spolszczenie gry Wyrmsun 5.3.6: instalacja i usuwanie.
# Użycie: perl instaluj.pl instaluj|usun <folder gry>
use strict;
use warnings;
use Cwd qw(abs_path);
use Digest::MD5 qw(md5_hex);
use File::Basename qw(dirname);
use File::Copy qw(copy);
use File::Find qw(find);
use File::Path qw(make_path remove_tree);

my ($mode, $game) = @ARGV;
die "Użycie: perl instaluj.pl instaluj|usun <folder gry>\n" unless defined $game && $mode =~ /^(instaluj|usun)$/;
$game =~ s{/+$}{};
die "To nie wygląda na folder gry Wyrmsun: $game\n" unless -f "$game/data/defines.txt" && -d "$game/interface" && -d "$game/translations";

my $src = dirname(abs_path($0));
my $bak = "$game/spolszczenie_kopia";
my $list = "$bak/lista.txt";

sub slurp { my ($f) = @_; open(my $h, '<:raw', $f) or die "Nie mogę otworzyć $f: $!\n"; local $/; my $t = <$h>; close $h; return defined $t ? $t : '' }
sub spew {
	my ($f, $t) = @_;
	make_path(dirname($f));
	# zapis przez plik tymczasowy, żeby przerwanie nie uszkodziło gry
	open(my $h, '>:raw', "$f.pltmp") or die "Nie mogę zapisać $f: $!\n";
	print $h $t or die "Nie mogę zapisać $f: $!\n";
	close $h or die "Nie mogę zapisać $f: $!\n";
	rename("$f.pltmp", $f) or die "Nie mogę zapisać $f: $!\n";
}
sub unesc { my ($s) = @_; my %e = (n => "\n", t => "\t", '\\' => '\\'); $s =~ s/\\([nt\\])/$e{$1}/g; return $s }

# plik => suma md5 wersji spolszczonej (N = plik dodany, nie ma oryginału)
my (%done, %added);
if (-f $list) {
	for (split /\n/, slurp($list)) {
		my ($k, $md5, $f) = split /\t/;
		next unless defined $f;
		$done{$f} = $md5;
		$added{$f} = 1 if $k eq 'N';
	}
}
sub save_list { spew($list, join('', map { ($added{$_} ? 'N' : 'Z') . "\t$done{$_}\t$_\n" } sort keys %done)) }

if ($mode eq 'usun') {
	die "Spolszczenie nie jest zainstalowane w: $game\n" unless %done;
	my ($n, $skip) = (0, 0);
	for my $f (sort keys %done) {
		my $p = "$game/$f";
		# plik zmieniony po instalacji (np. aktualizacja Steam) zostaje taki, jaki jest
		if (-f $p && md5_hex(slurp($p)) ne $done{$f}) { ++$skip; next }
		if ($added{$f}) { unlink $p } else { spew($p, slurp("$bak/$f")) }
		++$n;
	}
	remove_tree($bak);
	print "Przywrócono pliki: $n.\n";
	print "Pominięto pliki zmienione po instalacji: $skip.\n" if $skip;
	exit 0;
}

# oryginał pliku: kopia zapasowa, jeśli w grze leży nasza wersja; w innym razie plik z gry
sub original {
	my ($f) = @_;
	my $p = "$game/$f";
	return undef unless -f $p;
	my $t = slurp($p);
	if (exists $done{$f} && !$added{$f} && md5_hex($t) eq $done{$f} && -f "$bak/$f") {
		return slurp("$bak/$f");
	}
	return $t;
}
sub install {
	my ($f, $orig, $new) = @_;
	if (!defined $orig) { $added{$f} = 1 }
	else { delete $added{$f}; spew("$bak/$f", $orig) }
	$done{$f} = md5_hex($new);
	save_list();
	spew("$game/$f", $new);
}

print "Folder gry: $game\n";

# znacznik "k": krótki tekst (cel zadania, opcja dialogu), podmieniany w całych skryptach
my (%text, %short);
for (split /\n/, slurp("$src/teksty.tsv")) { my ($a, $b, $k) = split /\t/; $text{$a} = $b; $short{$a} = 1 if $k }

my %lines;
for (split /\n/, slurp("$src/wiersze.tsv")) {
	my ($f, $i, $a, $b) = split /\t/;
	push @{$lines{$f}}, [$i, unesc($a), unesc($b)];
}

my $keys = qr/(?:text|title|tooltip|hint|description|background|quote|notes|effects_string|requirements_string|build_restrictions_string|\w*objective\w*|specific_name)/;
my $luakeys = qr/(?:Description|Background|Quote|Hint|Notes|EffectsString|RequirementsString)/;
my $str = qr/(?:[^"\\]|\\.)*/s;
my $lstr = qr/(?:[^"\\\n]|\\.)*/;

my ($ntext, $nline, $nfile, @warn) = (0, 0, 0);
sub lookup { my ($s) = @_; my $k = $s; $k =~ s/\\'/'/g; return undef if $k =~ /^(?:only|true|false)\z/ || !exists $text{$k}; ++$ntext; return $text{$k} }

my %files = map { $_ => 1 } keys %lines;
find({ no_chdir => 1, wanted => sub {
	return unless -f $_ && /\.(txt|lua|smp|sms)$/;
	my $f = substr($_, length($game) + 1);
	return if $f =~ m{^data/(literary_texts|words|languages)/} || $f eq 'data/credits.txt';
	$files{$f} = 1;
} }, grep { -d } map { "$game/$_" } qw(data scripts maps));

for my $f (sort keys %files) {
	my $orig = original($f);
	if (!defined $orig) { push @warn, "brak pliku $f"; next }
	my $t = $orig;

	if ($lines{$f}) {
		my @l = split /\n/, $t, -1;
		for my $e (@{$lines{$f}}) {
			my ($i, $a, $b) = @$e;
			my @hit;
			for my $n ($i, 0 .. $#l) {
				next if $n > $#l;
				(my $x = $l[$n]) =~ s/\r$//;
				if ($x eq $a) { push @hit, $n; last if $n == $i }
			}
			if (!@hit || ($hit[0] != $i && @hit > 1)) { push @warn, "inna wersja pliku $f, wiersz " . ($i + 1); next }
			if ($l[$hit[0]] =~ /\r$/) { $b =~ s/\n/\r\n/g; $b .= "\r" }
			$l[$hit[0]] = $b;
			++$nline;
		}
		# numery wierszy odnoszą się do oryginału, bo nowe wiersze dopisujemy wewnątrz elementu listy
		$t = join("\n", @l);
	}

	if ($f =~ /\.txt$/) {
		$t =~ s{^([ \t]*$keys\s*\+?=\s*")($str)(")}{ my ($a, $s, $c) = ($1, $2, $3); my $r = lookup($s); $a . (defined $r ? $r : $s) . $c }gme;
		if ($f eq 'data/defines.txt') {
			$t =~ s{(\ntips = \{)(.*?)(\n\})}{ my ($a, $m, $c) = ($1, $2, $3); $m =~ s/^(\s*")($str)(")/my ($x, $s, $y) = ($1, $2, $3); my $r = lookup($s); $x . (defined $r ? $r : $s) . $y/gme; $a . $m . $c }se;
		}
	} elsif ($f !~ m{^interface/}) {
		$t =~ s{(\b$luakeys\s*=\s*(?:_\()?")($lstr)(")}{ my ($a, $s, $c) = ($1, $2, $3); my $r = lookup($s); $a . (defined $r ? $r : $s) . $c }ge;
		# pełne zdania w pozostałych miejscach skryptów (porady, dialogi, zdarzenia)
		$t =~ s{(")($lstr)(")}{ my ($a, $s, $c) = ($1, $2, $3); my $r = $short{$s} || $s =~ /^\S+(?: +\S+){3,}/ ? lookup($s) : undef; $a . (defined $r ? $r : $s) . $c }ge;
	}

	if ($t ne $orig) { install($f, $orig, $t); ++$nfile }
	elsif (exists $done{$f}) {
		# poprzednia wersja spolszczenia zmieniała ten plik, a ta już nie: wraca oryginał
		spew("$game/$f", $orig) if slurp("$game/$f") ne $orig;
		unlink "$bak/$f";
		delete $done{$f};
		save_list();
	}
}

install('translations/wyr-pl.po', original('translations/wyr-pl.po'), slurp("$src/wyr-pl.po"));
install('interface/pl.js', undef, slurp("$src/pl.js"));

print "Zmienione pliki: $nfile, podmienione teksty: $ntext, poprawki ekranów i zadań: $nline.\n";
if (@warn) {
	print "Uwaga, części poprawek nie dało się nałożyć (inna wersja gry?):\n";
	print "  - $_\n" for @warn > 15 ? (@warn[0 .. 14], '... i ' . (@warn - 15) . ' kolejnych') : @warn;
}
print "Gotowe.\n";
