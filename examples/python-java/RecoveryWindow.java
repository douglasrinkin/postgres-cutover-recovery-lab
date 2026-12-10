import java.time.Duration;
import java.time.OffsetDateTime;

public class RecoveryWindow {
    public static void main(String[] args) {
        String outageTime;
        String verifiedTime;
        if (args.length == 1 && args[0].equals("--clock-rollback")) {
            outageTime = "2026-11-01T01:30:00-06:00";
            verifiedTime = "2026-11-01T01:15:00-07:00";
        } else if (args.length == 0) {
            outageTime = "2026-12-01T23:40:00+00:00";
            verifiedTime = "2026-12-02T00:25:30+00:00";
        } else {
            System.err.println("Usage: java RecoveryWindow.java [--clock-rollback]");
            System.exit(1);
            return;
        }

        var outage = OffsetDateTime.parse(outageTime).toInstant();
        var verified = OffsetDateTime.parse(verifiedTime).toInstant();
        var target = Duration.ofMinutes(45);
        var elapsed = Duration.between(outage, verified);
        boolean meetsTarget = elapsed.compareTo(target) <= 0;

        System.out.println("Elapsed seconds: " + elapsed.toSeconds());
        System.out.println("Target seconds: " + target.toSeconds());
        System.out.println("Meets target: " + (meetsTarget ? "yes" : "no"));
    }
}
