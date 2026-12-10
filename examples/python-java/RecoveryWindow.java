import java.time.Duration;
import java.time.OffsetDateTime;

public class RecoveryWindow {
    public static void main(String[] args) {
        var outage = OffsetDateTime.parse("2026-12-01T23:40:00+00:00").toInstant();
        var verified = OffsetDateTime.parse("2026-12-02T00:25:30+00:00").toInstant();
        var target = Duration.ofMinutes(45);
        var elapsed = Duration.between(outage, verified);
        boolean meetsTarget = elapsed.compareTo(target) <= 0;

        System.out.println("Elapsed seconds: " + elapsed.toSeconds());
        System.out.println("Target seconds: " + target.toSeconds());
        System.out.println("Meets target: " + (meetsTarget ? "yes" : "no"));
    }
}
